#!/usr/bin/env python
"""
Email Testing Script for Django
Run this to test email sending functionality.

Usage: python test_email.py
"""

import os
import sys
import django

# Add the project directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mydjangoproject.settings')
django.setup()

from django.core.mail import send_mail
from django.conf import settings

def test_email():
    """Test email sending functionality"""
    
    print("=" * 60)
    print("EMAIL SENDING TEST")
    print("=" * 60)
    print(f"\nCurrent Email Backend: {settings.EMAIL_BACKEND}")
    print(f"Email Host: {settings.EMAIL_HOST or 'localhost (console)'}")
    print(f"Email Port: {settings.EMAIL_PORT}")
    print(f"Email Use TLS: {settings.EMAIL_USE_TLS}")
    print(f"Default From Email: {settings.DEFAULT_FROM_EMAIL}")
    
    print("\n" + "=" * 60)
    print("Sending test email...")
    print("=" * 60 + "\n")
    
    try:
        send_mail(
            subject="Test Email from Django",
            message="This is a test email to verify email sending functionality is working correctly.",
            from_email="test@example.com",
            recipient_list=["admin@example.com"],
            fail_silently=False,
        )
        print("\n✓ Email sent successfully!")
        print("\nNote: If using console backend (default), the email is printed above.")
        print("To use real SMTP, set environment variables:")
        print("  - DJANGO_EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend")
        print("  - DJANGO_EMAIL_HOST=smtp.gmail.com")
        print("  - DJANGO_EMAIL_PORT=587")
        print("  - DJANGO_EMAIL_HOST_USER=your-email@gmail.com")
        print("  - DJANGO_EMAIL_HOST_PASSWORD=your-app-password")
        
    except Exception as e:
        print(f"\n✗ Error sending email: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == '__main__':
    test_email()
