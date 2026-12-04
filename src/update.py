import json
import requests

def check_sound():
  raw_url = "https://raw.githubusercontent.com/Mojang/bedrock-samples/main/resource_pack/sounds/sound_definitions.json"
  response = requests.get(raw_url)
  response.raise_for_status()
  write_sound_data = []
  try:
    sound_data = response.json()
    names = sound_data["sound_definitions"]
    for i, name in enumerate(names):
      this_name = names[name]
      try:
        category = this_name["category"]
      except KeyError:
        category = "none"
      write_sound_data.append({"name": name, "category": category, "id": i})
    with open("src/sounds.json", "w", encoding="utf-8") as f:
      json.dump(write_sound_data, f, ensure_ascii=False, indent=4)
  except json.JSONDecodeError:
    pass

check_sound()
