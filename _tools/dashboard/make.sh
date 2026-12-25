#!/bin/sh
# Builds dashboard.html (abity.co.uk/dashboard) from the files in this folder.
cd "$(dirname "$0")" && { cat head.html; echo '<input id="files" type="file" accept=".json,application/json" multiple hidden>'; echo '<script>'; cat data.js demo.js views.js folder.js app.js; echo '</script></body></html>'; } > ../../dashboard.html
