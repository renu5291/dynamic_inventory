#!/usr/bin/env python3

import json

inventory = {
    "all": {
        "hosts": [
            "serverc.lab.example.com",
            "serverd.lab.example.com"
        ],
        "vars": {
            "ansible_user": "your_ssh_user",  # 🔁 Replace with actual SSH user
            "ansible_ssh_private_key_file": "~/.ssh/id_rsa"
        }
    }
}

print(json.dumps(inventory))
