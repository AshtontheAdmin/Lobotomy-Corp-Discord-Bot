"""
Lobotomy Corp abnormality data and risk/work logic.
Risk levels: ZAYIN (lowest) → TETH → HE → WAW → ALEPH (highest)
"""

import random

# ── Abnormality definitions ──────────────────────────────────────────────────
ABNORMALITIES = {
    "one_sin": {
        "name": "One Sin and Hundreds of Good Deeds",
        "risk": "ZAYIN",
        "emoji": "🕊️",
        "description": "A small, harmless-looking entity. Easy to manage.",
        "work_flavor": [
            "The agent prayed alongside One Sin. Nothing bad happened.",
            "One Sin accepted the work session peacefully.",
            "The agent completed the work without incident."
        ],
        "breach_flavor": "One Sin has escaped — wandering the halls looking confused.",
        "suppress_flavor": "One Sin was re-contained after a brief chase.",
    },
    "punishing_bird": {
        "name": "Punishing Bird",
        "risk": "ZAYIN",
        "emoji": "🐦",
        "description": "A tiny bird that pecks at those it deems guilty.",
        "work_flavor": [
            "The agent was pecked. Just a little. They're fine.",
            "Punishing Bird delivered swift justice for a minor offense.",
            "The session went fine. The bird stared the whole time."
        ],
        "breach_flavor": "Punishing Bird is out! It's aggressively pecking everyone nearby.",
        "suppress_flavor": "Punishing Bird was lured back with bread crumbs.",
    },
    "beauty_beast": {
        "name": "Beauty and the Beast",
        "risk": "TETH",
        "emoji": "🌹",
        "description": "An entity of duality. Rewarding but unpredictable.",
        "work_flavor": [
            "The agent emerged... changed. But alive.",
            "Beauty smiled. Beast did not.",
            "The work session ended ambiguously. The agent won't talk about it."
        ],
        "breach_flavor": "Beauty and the Beast have breached — two contradictory forces rampaging through the facility.",
        "suppress_flavor": "After a difficult battle, Beauty and the Beast were re-contained.",
    },
    "big_bird": {
        "name": "Big Bird",
        "risk": "HE",
        "emoji": "🦅",
        "description": "A massive avian entity. Do NOT let it out.",
        "work_flavor": [
            "The agent survived. Barely.",
            "Big Bird watched with unblinking eyes the entire session.",
            "The work was... tense. Energy collected. Agent needs a break."
        ],
        "breach_flavor": "**ALERT: BIG BIRD HAS BREACHED CONTAINMENT.** All agents to emergency stations!",
        "suppress_flavor": "Big Bird was suppressed after heavy casualties. The facility mourns.",
    },
    "nothing_there": {
        "name": "Nothing There",
        "risk": "ALEPH",
        "emoji": "❓",
        "description": "It doesn't exist. Except when it does. ALEPH-class threat.",
        "work_flavor": [
            "The agent returned. Or something wearing the agent returned.",
            "Nothing happened. That's what worries us.",
            "Work complete. We think. It's hard to tell with this one."
        ],
        "breach_flavor": "🚨 **CRITICAL: NOTHING THERE HAS BREACHED.** FACILITY-WIDE LOCKDOWN. ALL PERSONNEL EVACUATE.",
        "suppress_flavor": "Nothing There was suppressed. We lost good agents today.",
    },
    "spider_bud": {
        "name": "Spider Bud",
        "risk": "TETH",
        "emoji": "🕷️",
        "description": "Spawns smaller spiders when agitated. Keep it calm.",
        "work_flavor": [
            "The agent worked carefully. No spider swarms today.",
            "Spider Bud appreciated the attention. Probably.",
            "A few small spiders appeared but were quickly swept away."
        ],
        "breach_flavor": "Spider Bud has breached! The hallways are filling with spiderlings!",
        "suppress_flavor": "Spider Bud and most of its offspring were contained. Mostly.",
    },
    "laetitia": {
        "name": "Laetitia",
        "risk": "TETH",
        "emoji": "🍬",
        "description": "A cheerful child offering gifts. Don't accept them.",
        "work_flavor": [
            "Laetitia offered the agent a gift. The agent wisely declined.",
            "The session was cheerful. Suspiciously cheerful.",
            "Laetitia smiled throughout. The agent is trying not to think about it."
        ],
        "breach_flavor": "Laetitia is loose, handing out 'gifts' to everyone she meets. Do NOT accept them.",
        "suppress_flavor": "Laetitia was guided back to containment. Several agents accepted gifts. They are being monitored.",
    },
    "forsaken_murderer": {
        "name": "Forsaken Murderer",
        "risk": "HE",
        "emoji": "🔪",
        "description": "A condemned soul. Dangerous. Approach with caution.",
        "work_flavor": [
            "The agent survived the session. Their hands are shaking.",
            "The Forsaken Murderer was worked. It did not go quietly.",
            "Energy extracted. Agent needs immediate psychological evaluation."
        ],
        "breach_flavor": "**ALERT: Forsaken Murderer has breached!** Arm all available agents!",
        "suppress_flavor": "The Forsaken Murderer was put down. A grim day for the facility.",
    },
}

RISK_COLORS = {
    "ZAYIN": 0x00FF88,   # Green
    "TETH": 0xFFFF00,    # Yellow
    "HE": 0xFF8800,      # Orange
    "WAW": 0xFF4400,     # Red-orange
    "ALEPH": 0xFF0000,   # Red
}

RISK_DANGER = {
    "ZAYIN": 0.05,   # 5% chance of bad outcome
    "TETH": 0.15,
    "HE": 0.30,
    "WAW": 0.45,
    "ALEPH": 0.60,   # 60% chance of bad outcome
}

RISK_REWARDS = {
    "ZAYIN": (10, 20),
    "TETH": (20, 40),
    "HE": (40, 70),
    "WAW": (60, 100),
    "ALEPH": (80, 150),
}

def get_abnormality(key: str):
    return ABNORMALITIES.get(key)

def all_abnormality_keys():
    return list(ABNORMALITIES.keys())

def random_abnormality_key():
    return random.choice(list(ABNORMALITIES.keys()))

def work_result(abnormality_key: str) -> dict:
    """Simulate a work session. Returns result dict."""
    abn = ABNORMALITIES[abnormality_key]
    risk = abn["risk"]
    danger = RISK_DANGER[risk]
    reward_range = RISK_REWARDS[risk]

    bad_outcome = random.random() < danger
    energy = random.randint(*reward_range) if not bad_outcome else random.randint(1, reward_range[0] // 2)
    flavor = random.choice(abn["work_flavor"])

    return {
        "success": not bad_outcome,
        "energy": energy,
        "flavor": flavor,
        "risk": risk,
    }
