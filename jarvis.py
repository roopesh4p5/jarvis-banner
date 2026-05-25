#!/usr/bin/env python3
import subprocess
import os
import sys

# ANSI Colors for that Jarvis UI feel
CYAN = "\033[1;36m"
WHITE = "\033[1;37m"
GREEN = "\033[1;32m"
RESET = "\033[0m"
BOLD = "\033[1m"

def get_cmd_output(cmd):
    try:
        return subprocess.check_output(cmd, shell=True).decode().strip()
    except:
        return "N/A"

def get_uptime():
    uptime_p = get_cmd_output("uptime -p")
    parts = uptime_p.replace("up ", "").split(", ")
    res = []
    for p in parts:
        val = p.split(" ")[0]
        if "day" in p: res.append(f"{val}d")
        elif "hour" in p: res.append(f"{val}h")
        elif "minute" in p: res.append(f"{val}m")
    return " ".join(res[:2])

def get_memory():
    try:
        mem = get_cmd_output("free -m | grep Mem")
        parts = mem.split()
        total_mb = int(parts[1])
        used_mb = int(parts[2])
        return f"{used_mb/1024:.1f}GB / {total_mb/1024:.1f}GB"
    except:
        return "N/A"

def get_pkgs():
    return get_cmd_output("dpkg --get-selections | wc -l")

import json

def get_github_data():
    try:
        output = get_cmd_output("gh api user")
        data = json.loads(output)
        return {
            "name": data.get("name", "Roopesh"),
            "login": data.get("login", "roopesh4p5"),
            "repos": data.get("public_repos", 0),
            "followers": data.get("followers", 0),
            "following": data.get("following", 0),
            "bio": data.get("bio", "")
        }
    except:
        return None

def print_ui():
    user = "roopesh"
    brand = get_cmd_output("getprop ro.product.brand")
    model = get_cmd_output("getprop ro.product.model")
    os_ver = get_cmd_output("getprop ro.build.version.release")
    kernel = get_cmd_output("uname -r").split("-")[0] + "-android"
    
    gh_data = get_github_data()
    
    # Android ASCII Logo
    logo = [
        "         -o          o-",
        "          +hydNNNNdyh+",
        "        +mMMMMMMMMMMMMm+",
        "      `dMMm:NMMMMMMN:mMMd`",
        "      hMMMMMMMMMMMMMMMMMMh",
        "  ..  yyyyyyyyyyyyyyyyyyyy  ..",
        ".mMMm`MMMMMMMMMMMMMMMMMMMM`mMMm.",
        ":MMMM-MMMMMMMMMMMMMMMMMMMM-MMMM:",
        ":MMMM-MMMMMMMMMMMMMMMMMMMM-MMMM:",
        ":MMMM-MMMMMMMMMMMMMMMMMMMM-MMMM:",
        ":MMMM-MMMMMMMMMMMMMMMMMMMM-MMMM:",
        "-MMMM-MMMMMMMMMMMMMMMMMMMM-MMMM-",
        " +yy+ MMMMMMMMMMMMMMMMMMMM +yy+",
        "      mMMMMMMMMMMMMMMMMMMm",
        "      `/++MMMMh++hMMMM++/`",
        "          MMMMo  oMMMM",
        "          MMMMo  oMMMM",
        "          oNMm-  -mMNs"
    ]

    # Combined Right Side Info
    right_side = []
    
    # User Profile (Upper part of right side)
    right_side.append(f"{CYAN}USER PROFILE{RESET}")
    if gh_data:
        right_side.extend([
            f"{WHITE}NAME     :{RESET} {gh_data['name']}",
            f"{WHITE}GITHUB   :{RESET} @{gh_data['login']}",
            f"{WHITE}REPOS    :{RESET} {gh_data['repos']}",
            f"{WHITE}FOLLOWERS:{RESET} {gh_data['followers']}",
            f"{WHITE}FOLLOWING:{RESET} {gh_data['following']}",
        ])
    else:
        right_side.append(f"{WHITE}GITHUB   :{RESET} Not Connected")
    
    # Spacer
    right_side.append("")
    
    # System Status (Lower part of right side)
    right_side.extend([
        f"{CYAN}SYSTEM STATUS{RESET}",
        f"{WHITE}DEVICE   :{RESET} {brand} {model}",
        f"{WHITE}OS       :{RESET} Android {os_ver}",
        f"{WHITE}KERNEL   :{RESET} {kernel}",
        f"{WHITE}UPTIME   :{RESET} {get_uptime()}",
        f"{WHITE}MEMORY   :{RESET} {get_memory()}",
        f"{WHITE}PACKAGES :{RESET} {get_pkgs()}",
    ])

    # Print Header
    print(f"\n{BOLD}{user}@{brand.lower()}{RESET}")
    divider = "────────────────────────────────────────────────────────────────────────"
    print(f"{CYAN}{divider}{RESET}")
    
    # Calculate vertical centering offset
    logo_h = len(logo)
    info_h = len(right_side)
    offset = max(0, (logo_h - info_h) // 2)
    
    # Pad to match logo height
    max_height = max(logo_h, info_h + offset)
    logo_width = 35
    
    for i in range(max_height):
        logo_line = logo[i] if i < logo_h else ""
        l_part = f"{GREEN}{logo_line.ljust(logo_width)}{RESET}"
        
        # Calculate index for right_side with offset
        info_idx = i - offset
        r_part = right_side[info_idx] if 0 <= info_idx < info_h else ""
        print(f" {l_part}  {r_part}")

    print(f"{CYAN}{divider}{RESET}\n")

if __name__ == "__main__":
    print_ui()
