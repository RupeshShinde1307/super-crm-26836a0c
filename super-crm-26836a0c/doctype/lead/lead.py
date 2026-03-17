Certainly! Below is the code for the `Lead` DocType in the Frappe framework.

### 1. Python Controller (`lead.py`)

```python
# lead_management/lead_management/doctype/lead/lead.py

from frappe.model.document import Document

class Lead(Document):
    def validate(self):
        self.validate_lead_name()

    def validate_lead_name(self):
        if not self.lead_name:
            frappe.throw(_("Lead Name is required"))

    def on_update(self):
        frappe.msgprint(_("Lead {0} has been updated").format(self.name))

    def before_save(self):
        self.set_stage_default()

    def set_stage_default(self):
        if not self.stage:
            self.stage = "New"
```

### 2. Client Script (`lead.js`)

```javascript
// lead_management/lead_management/doctype/lead/lead.js

frappe.ui.form.on('Lead', {
    refresh: function(frm) {
        if (!frm.doc.stage) {
            frm.set_value('stage', 'New');
        }
    },
    lead_name: function(frm) {
        if (!frm.doc.lead_name) {
            frappe.msgprint(__('Please enter a Lead Name'));
        }
    }
});
```

### 3. Server Script (Optional)

If you need a server script for additional server-side logic, you can create one. Here's an example of a server script that sends a welcome email when a new lead is created:

```python
# lead_management/lead_management/doctype/lead/lead_server_script.py

import frappe

def send_welcome_email(doc, method):
    if method == "after_insert":
        subject = "Welcome to Our CRM"
        message = f"Hello {doc.lead_name},\n\nThank you for your interest. We will get back to you shortly."
        recipients = [doc.contact_details]
        
        frappe.sendmail(
            recipients=recipients,
            subject=subject,
            message=message
        )

# Hook this function to the Lead doctype events
doc_events = {
    "Lead": {
        "after_insert": "lead_management.lead_management.doctype.lead.lead_server_script.send_welcome_email"
    }
}
```

### Notes:
- Ensure that the `contact_details` field is linked to a valid DocType that contains email addresses.
- The `stage` field is set to "New" by default if not specified.
- The server script is optional and should be hooked in your app's `hooks.py` file if used.

These scripts follow Frappe's best practices and conventions, ensuring a robust implementation for the `Lead` DocType.