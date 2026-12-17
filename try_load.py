from models.user import User
from utils.storage import load_data

load_data()
for user in User.all_users:
    print(user, user.get_projects())
