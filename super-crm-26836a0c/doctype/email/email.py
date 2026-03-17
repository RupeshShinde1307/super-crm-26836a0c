Certainly! Below is the generated code for the `Email` DocType in the `Email Integration` module.

### 1. Python Controller (`email.py`)

```python
# email_integration/email_integration/doctype/email/email.py

from frappe.model.document import Document
import frappe
from frappe.utils import nowdate

class Email(Document):
    def before_save(self):
        # Ensure the sent_date is set to the current date if not already set
        if not self.sent_date:
            self.sent_date = nowdate()

    def validate(self):
        # Validate that recipient email is in correct format
        if self.recipient and not frappe.utils.validate_email_address(self.recipient):
            frappe.throw(f"Invalid email address: {self.recipient}")

    def on_submit(self):
        # Logic to send email when the document is submitted
        self.send_email()

    def send_email(self):
        # Placeholder for email sending logic
        frappe.sendmail(
            recipients=self.recipient,
            subject=self.email_subject,
            message=self.email_body
        )
        frappe.msgprint(f"Email sent to {self.recipient}")

```

### 2. Client Script (`email.js`)

```javascript
// email_integration/email_integration/doctype/email/email.js

frappe.ui.form.on('Email', {
    refresh: function(frm) {
        if (!frm.is_new()) {
            frm.add_custom_button(__('Send Email'), function() {
                frm.call('send_email').then(response => {
                    if (response.message) {
                        frappe.msgprint(__('Email sent successfully'));
                    }
                });
            });
        }
    }
});
```

### 3. Server Script (if requested)

If you need a server script for additional server-side logic, please specify the exact requirements or logic you want to implement. For now, the `send_email` method in the Python controller handles the email sending logic.

### Notes:
- The `before_save` method ensures that the `sent_date` is set to the current date if it is not already set.
- The `validate` method checks if the recipient's email address is valid.
- The `on_submit` method automatically sends an email when the document is submitted.
- The client script adds a custom button to manually send the email from the form interface.

Make sure to adjust the email sending logic according to your actual email server configuration and requirements.