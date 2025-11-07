from nicegui import ui
import os
ui.label("App is working")
ui.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8080)), reload=False)
