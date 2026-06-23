import requests
import sys

username = input('Insert username:\n')
r = requests.get(url = f'https://api.github.com/users/{username}/repos')

if r.status_code != 200:
	print(f"Username {username} does not exist.")
	sys.exit(1)

star_count = 0
language_count = 0
language_dict = {}

for repo in r.json():
	star_count += repo["stargazers_count"]
	language = repo.get("language")

	if language is not None:
		if language in language_dict:
			language_dict[language] += 1
		else:
			language_dict[language] = 1

language_count = len(language_dict)
most_used = max(language_dict, key=language_dict.get)
print(f"User {username} has used {language_count} languages, mostly {most_used} in his repos.")
print(f"The user has {star_count} stars.")