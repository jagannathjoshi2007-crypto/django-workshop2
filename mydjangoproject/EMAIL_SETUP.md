# Email Sending Setup Guide

## Current Status
✅ Email sending is **configured and working**.

## How It Works

### 1. **Console Backend (Current Default)**
- Emails are printed to the terminal instead of being sent
- Perfect for development and testing
- No external service required
- No credentials needed

### 2. **Contact Form**
- Navigate to `/contact/` on the website
- Fill out the form with:
  - Name
  - Email address
  - Subject
  - Message
- Click "Send Email"
- The email will be printed in the terminal

## Testing Email Sending

### Method 1: Using Test Script
Run the email test script to verify configuration:
```bash
cd c:\Users\Mr. Joshi\Downloads\django\xyz\mydjangoproject
python test_email.py
```

Expected output: Email content printed to console with headers.

### Method 2: Using Django Contact Form
1. Open browser: http://127.0.0.1:8000/contact/
2. Login if needed
3. Fill out the contact form
4. Submit
5. Check the terminal - the email will be printed there

## Configuring Real Email (SMTP)

To send real emails (Gmail, Outlook, SendGrid, etc.), create a `.env` file:

```bash
DJANGO_EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
DJANGO_EMAIL_HOST=smtp.gmail.com
DJANGO_EMAIL_PORT=587
DJANGO_EMAIL_USE_TLS=true
DJANGO_EMAIL_HOST_USER=your-email@gmail.com
DJANGO_EMAIL_HOST_PASSWORD=your-app-password
DJANGO_DEFAULT_FROM_EMAIL=your-email@gmail.com
```

See `.env.example` for more providers (Outlook, SendGrid, etc.).

### Installing python-dotenv (to load .env file)
```bash
pip install python-dotenv
```

Then update `settings.py` to load .env variables:
```python
from dotenv import load_dotenv
load_dotenv()
```

## Email Recipients

**Current Configuration:**
- Recipient: `admin@example.com` (change in `views.py`)
- From Email: User's email from contact form

**To change recipient:**
Edit [views.py](helloworld/views.py) line ~25:
```python
recipient_list=['your-email@example.com'],
```

## Troubleshooting

### Email not showing in terminal?
- Check that Django development server is running
- Ensure console backend is set: `DJANGO_EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend`

### Gmail SMTP errors?
- Enable "Less secure app access" OR use "App Password" (recommended)
- Check firewall/proxy isn't blocking port 587

### "SMTPAuthenticationError"?
- Verify email credentials are correct
- For Gmail, use App Password not regular password
- Check TLS is enabled for port 587

## Email Features Implemented

✅ Contact form with validation
✅ Error handling and user feedback
✅ Console email backend (development)
✅ SMTP configuration support (production)
✅ From/To address customization
✅ Email subject customization
✅ Terminal logging of sent emails

## Files Modified

- `helloworld/views.py` - Enhanced `contactusview` with error handling
- `settings.py` - Email configuration (already present)
- `test_email.py` - Email testing script (new)
- `.env.example` - Configuration examples (new)
