Certainly! Below is the code for the Frappe application based on the provided DocType schema for "Task" in the "Task Management" module.

### 1. Python Controller (`task.py`)

```python
# task_management/task_management/doctype/task/task.py

from frappe.model.document import Document
import frappe
from frappe.utils import nowdate

class Task(Document):
    def validate(self):
        self.validate_due_date()
        self.validate_status()

    def validate_due_date(self):
        if self.due_date and self.due_date < nowdate():
            frappe.throw("Due Date cannot be in the past.")

    def validate_status(self):
        valid_statuses = ["Open", "In Progress", "Completed", "Cancelled"]
        if self.status not in valid_statuses:
            frappe.throw(f"Status must be one of {', '.join(valid_statuses)}.")
```

### 2. Client Script (`task.js`)

```javascript
// task_management/task_management/doctype/task/task.js

frappe.ui.form.on('Task', {
    refresh: function(frm) {
        if (frm.doc.status === 'Completed') {
            frm.set_df_property('task_name', 'read_only', 1);
            frm.set_df_property('assigned_to', 'read_only', 1);
            frm.set_df_property('due_date', 'read_only', 1);
        }
    },
    status: function(frm) {
        if (frm.doc.status === 'Completed') {
            frappe.msgprint(__('Congratulations on completing the task!'));
        }
    }
});
```

### 3. Server Script (Optional)

If you need a server script for specific server-side logic, please specify the requirements. For now, here's a simple example that could be used to automatically notify the assigned user when a task is created:

```python
# task_management/task_management/doctype/task/task_server_script.py

import frappe

def notify_assigned_user(doc, method):
    if doc.assigned_to:
        user_email = frappe.db.get_value("User", doc.assigned_to, "email")
        if user_email:
            frappe.sendmail(
                recipients=user_email,
                subject=f"New Task Assigned: {doc.task_name}",
                message=f"Dear {doc.assigned_to},<br><br>You have been assigned a new task: <b>{doc.task_name}</b>.<br>Due Date: {doc.due_date}<br>Status: {doc.status}<br><br>Regards,<br>Task Management Team"
            )

# Hook this function to the 'after_insert' event in hooks.py
```

### Hook Configuration (`hooks.py`)

To use the server script, you need to add a hook in your `hooks.py` file:

```python
# task_management/hooks.py

doc_events = {
    "Task": {
        "after_insert": "task_management.task_management.doctype.task.task_server_script.notify_assigned_user"
    }
}
```

These scripts follow Frappe's best practices and conventions, ensuring a robust and maintainable application. Adjust the server script as needed based on your specific requirements.