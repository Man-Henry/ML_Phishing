import base64
import email
from email.message import Message
from bs4 import BeautifulSoup
from googleapiclient.discovery import build
from google.oauth2.credentials import Credentials
import re

class GmailClient:
    """Client to interact with Gmail API and parse emails."""
    
    def __init__(self, credentials_dict: dict):
        """
        Initialize with credentials dict stored in Flask session.
        """
        self.credentials = Credentials(
            token=credentials_dict['token'],
            refresh_token=credentials_dict.get('refresh_token'),
            token_uri=credentials_dict.get('token_uri'),
            client_id=credentials_dict.get('client_id'),
            client_secret=credentials_dict.get('client_secret'),
            scopes=credentials_dict.get('scopes')
        )
        self.service = build('gmail', 'v1', credentials=self.credentials)

    def _refresh_token_if_needed(self):
        """
        google-auth automatically refreshes the token when making API calls 
        if refresh_token is provided. We just need to check if it's expired 
        and refresh it explicitly if we want to save the new token back to session.
        """
        if self.credentials.expired and self.credentials.refresh_token:
            from google.auth.transport.requests import Request
            self.credentials.refresh(Request())
            return self.credentials_to_dict()
        return None

    def credentials_to_dict(self):
        """Convert current credentials back to dict for session storage."""
        return {
            'token': self.credentials.token,
            'refresh_token': self.credentials.refresh_token,
            'token_uri': self.credentials.token_uri,
            'client_id': self.credentials.client_id,
            'client_secret': self.credentials.client_secret,
            'scopes': self.credentials.scopes
        }

    def get_inbox(self, max_results=20, page_token=None):
        """Fetch latest emails from inbox."""
        results = self.service.users().messages().list(
            userId='me', 
            labelIds=['INBOX'], 
            maxResults=max_results,
            pageToken=page_token
        ).execute()
        
        messages = results.get('messages', [])
        next_page_token = results.get('nextPageToken')
        
        emails = []
        for msg in messages:
            # Fetch snippet and basic headers
            msg_data = self.service.users().messages().get(
                userId='me', id=msg['id'], format='metadata', 
                metadataHeaders=['Subject', 'From', 'Date']
            ).execute()
            
            headers = msg_data.get('payload', {}).get('headers', [])
            subject = next((h['value'] for h in headers if h['name'].lower() == 'subject'), '(No Subject)')
            sender = next((h['value'] for h in headers if h['name'].lower() == 'from'), '(Unknown)')
            date = next((h['value'] for h in headers if h['name'].lower() == 'date'), '')
            
            emails.append({
                'id': msg['id'],
                'subject': subject,
                'sender': sender,
                'date': date,
                'snippet': msg_data.get('snippet', '')
            })
            
        return {
            'emails': emails,
            'next_page_token': next_page_token
        }

    def get_message(self, message_id):
        """
        Fetch full email and parse MIME structure.
        Returns headers dict, plain text body, html body, and list of URLs.
        """
        # Fetch raw format for full parsing
        result = self.service.users().messages().get(
            userId='me', id=message_id, format='raw'
        ).execute()
        
        msg_raw = base64.urlsafe_b64decode(result['raw'].encode('ASCII'))
        mime_msg = email.message_from_bytes(msg_raw)
        
        # 1. Parse Headers
        headers = self.parse_email_headers(mime_msg)
        
        # 2. Parse Body (Text and HTML)
        body_text = ""
        body_html = ""
        
        if mime_msg.is_multipart():
            for part in mime_msg.walk():
                content_type = part.get_content_type()
                content_disposition = str(part.get("Content-Disposition"))
                
                if "attachment" not in content_disposition:
                    try:
                        payload = part.get_payload(decode=True)
                        if payload:
                            decoded = payload.decode('utf-8', errors='replace')
                            if content_type == "text/plain":
                                body_text += decoded + "\n"
                            elif content_type == "text/html":
                                body_html += decoded + "\n"
                    except:
                        pass
        else:
            try:
                payload = mime_msg.get_payload(decode=True)
                if payload:
                    decoded = payload.decode('utf-8', errors='replace')
                    if mime_msg.get_content_type() == "text/html":
                        body_html = decoded
                    else:
                        body_text = decoded
            except:
                pass
                
        # 3. Extract URLs from HTML
        urls = self.extract_urls_from_html(body_html) if body_html else []
        # Fallback to extracting from text if no HTML
        if not urls and body_text:
            url_pattern = r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+'
            urls = re.findall(url_pattern, body_text)
            
        return {
            'headers': headers,
            'body_text': body_text,
            'body_html': body_html,
            'urls': list(set(urls)) # Remove duplicates
        }

    @staticmethod
    def extract_urls_from_html(html_content):
        """Extract all href links from HTML using BeautifulSoup."""
        if not html_content:
            return []
        soup = BeautifulSoup(html_content, 'lxml')
        urls = []
        for a_tag in soup.find_all('a', href=True):
            href = a_tag['href']
            if href.startswith('http://') or href.startswith('https://'):
                urls.append(href)
        return urls

    @staticmethod
    def parse_email_headers(mime_msg: Message):
        """
        Extract relevant headers including Authentication-Results for SPF/DKIM/DMARC.
        """
        headers = {}
        # Get standard headers
        for key in ['Subject', 'From', 'To', 'Date', 'Message-ID']:
            headers[key] = str(mime_msg.get(key, ''))
            
        # Parse Authentication-Results
        auth_results = str(mime_msg.get('Authentication-Results', '')).lower()
        
        # Default to fail/none (0)
        headers['SPF-Result'] = 'fail'
        headers['DKIM-Signature'] = '' # If not empty, detector assumes pass
        headers['DMARC-Result'] = 'fail'
        
        if 'spf=pass' in auth_results:
            headers['SPF-Result'] = 'pass'
            
        if 'dkim=pass' in auth_results:
            headers['DKIM-Signature'] = 'verified'
            
        if 'dmarc=pass' in auth_results:
            headers['DMARC-Result'] = 'pass'
            
        return headers
