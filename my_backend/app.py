from flask import Flask
from flask_mysqldb import MySQL
from config.db_config import Config
from controllers.user_controller import user_bp, init_controller
from services.user_service import UserService

# 1. Create Flask app
app = Flask(__name__)

# 2. Load config from config file
app.config.from_object(Config)

# 3. Connect MySQL
mysql = MySQL(app)

# 4. Create service and attach to controller
with app.app_context():
    service = UserService(mysql)
    init_controller(service)

# 5. Register routes
app.register_blueprint(user_bp)

# 6. Start server
if __name__ == "__main__":
    app.run(debug=True)