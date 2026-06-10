/* =============================================
   Network Defense Institute Management System
   Main JavaScript
   ============================================= */

document.addEventListener('DOMContentLoaded', function() {
    // Auto-dismiss alerts after 5 seconds
    setTimeout(function() {
        document.querySelectorAll('.alert-dismissible').forEach(function(alert) {
            var bsAlert = bootstrap.Alert.getInstance(alert);
            if (bsAlert) bsAlert.close();
        });
    }, 5000);
});

// Toggle sidebar collapse
function toggleSidebar() {
    var sidebar = document.getElementById('sidebar');
    var mainContent = document.getElementById('mainContent');
    if (sidebar && mainContent) {
        sidebar.classList.toggle('collapsed');
    }
}

// Confirm dialog for delete actions
function confirmDelete(message) {
    return confirm(message || '确定要删除吗？此操作不可撤销。');
}
