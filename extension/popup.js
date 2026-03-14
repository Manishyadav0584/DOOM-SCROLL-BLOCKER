document.addEventListener('DOMContentLoaded', function() {
    const toggleBtn = document.getElementById('toggleBtn');
    const statusDot = document.querySelector('.status-dot');

    // Load current state
    chrome.storage.local.get(['shieldEnabled'], function(result) {
        let isEnabled = result.shieldEnabled !== false; // Default true
        updateUI(isEnabled);
    });

    // Toggle on click
    toggleBtn.addEventListener('click', function() {
        chrome.storage.local.get(['shieldEnabled'], function(result) {
            let isEnabled = result.shieldEnabled !== false;
            let newState = !isEnabled;
            
            chrome.storage.local.set({ shieldEnabled: newState }, function() {
                updateUI(newState);
                // Reload the active tab to apply/remove changes
                chrome.tabs.query({active: true, currentWindow: true}, function(tabs) {
                    chrome.tabs.reload(tabs[0].id);
                });
            });
        });
    });

    function updateUI(isEnabled) {
        if (isEnabled) {
            toggleBtn.textContent = "Disable Focus Mode";
            toggleBtn.style.background = "linear-gradient(135deg, #ef4444, #b91c1c)"; // Red for disable
            statusDot.style.background = "#22c55e"; // Green dot
            statusDot.style.boxShadow = "0 0 6px #22c55e";
        } else {
            toggleBtn.textContent = "Enable Focus Mode";
            toggleBtn.style.background = "linear-gradient(135deg, #6366f1, #8b5cf6)"; // Purple for enable
            statusDot.style.background = "#ef4444"; // Red dot
            statusDot.style.boxShadow = "0 0 6px #ef4444";
        }
    }
});