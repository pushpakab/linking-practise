import json

with open("google_users.json", "r") as g:
    google_users = json.load(g)

with open("slack_users.json", "r") as s:
    slack_users = json.load(s)

slack_emails = [u["email"] for u in slack_users]

new_users = [u for u in google_users if u["email"] not in slack_emails]

print("Users to add to Slack")
for u in new_users:
    print(f"- {u['name']} ({u['email']})")

slack_users.extend(new_users)

with open("slack_users.json", "w") as s:
    json.dump(slack_users,s,indent=2)

print("\n Slack database updated")