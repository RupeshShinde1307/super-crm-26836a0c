Certainly! Below is the code for the Frappe application based on the provided DocType schema for "Report".

### 1. Python Controller (`report.py`)

```python
# report.py
from frappe.model.document import Document

class Report(Document):
    def before_save(self):
        # Ensure report_name is not empty
        if not self.report_name:
            frappe.throw(_("Report Name is required"))

    def validate(self):
        # Validate report_type selection
        valid_report_types = ["Summary", "Detailed", "Graphical"]
        if self.report_type not in valid_report_types:
            frappe.throw(_("Invalid Report Type selected"))

    def on_update(self):
        # Log the update action
        frappe.logger().info(f"Report {self.name} updated.")

    def on_trash(self):
        # Log the delete action
        frappe.logger().info(f"Report {self.name} deleted.")
```

### 2. Client Script (`report.js`)

```javascript
// report.js
frappe.ui.form.on('Report', {
    refresh: function(frm) {
        // Add custom button to generate report
        frm.add_custom_button(__('Generate Report'), function() {
            frappe.msgprint(__('Report generation is not implemented yet.'));
        });
    },
    report_type: function(frm) {
        // Validate report type selection
        const validReportTypes = ["Summary", "Detailed", "Graphical"];
        if (!validReportTypes.includes(frm.doc.report_type)) {
            frappe.msgprint(__('Please select a valid Report Type.'));
            frm.set_value('report_type', '');
        }
    }
});
```

### 3. Server Script (if requested)

If you need a server script for a specific purpose, please provide more details about the functionality you want to implement. For example, if you want to automatically generate a report on a specific event or schedule, I can help create a server script for that.

### Additional Notes

- **Permissions**: Since no specific permissions are defined, ensure that you configure the necessary role-based permissions in the Frappe Desk for this DocType.
- **Report Type Options**: The client script and server-side validation assume specific report types ("Summary", "Detailed", "Graphical"). Adjust these as needed based on your application's requirements.
- **Logging**: The Python controller includes basic logging for update and delete actions. Adjust the logging level and messages as needed for your application.