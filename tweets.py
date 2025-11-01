from Scweet.scweet import Scweet
from Scweet.utils import create_mailtm_email

scweet = Scweet(proxy=None, cookies=None, cookies_path='cookies',
                user_agent=None, disable_images=True, env_path='/Users/shivanshu/PycharmProjects/twitter-tweets/.env',
                n_splits=-1, concurrency=5, headless=False, scroll_ratio=100)

# Get followers (⚠️ requires login)
#followers = scweet.get_followers(handle="CNBCTV18Live", login=True, stay_logged_in=True, sleep=1)
#print(followers)

# Get user profile data
#infos = scweet.get_user_information(handles=["CNBCTV18Live"], login=True)
#print(infos)

# Scrape tweets
results = scweet.scrape(
  since="2025-10-31",
  from_account="NDTVProfitIndia",  # Add this parameter to filter by handle
  until="2025-11-01",
  save_dir='tweets-output',
  custom_csv_name='tweets.csv'
)
print(len(results))