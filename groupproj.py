# region DATA AND ENUMS
from enum import Enum, auto
from collections import Counter

import random
import time
class Role(Enum):
    TANK = auto()
    DPS = auto()

# The "Database" of all units
UNIT_DATA = {
    Role.TANK: {
        "Mud Spirit": {"hp": 60, "atk": 4, "spd": 2, "spec": 8, "gold": 3, "rnd": 1, "tier": 1, "shop": 1,
                       "ability": "Harden Mud", "desc": "[START]: Gain spec HP for each teammate."},
        "Fat Rat": {"hp": 50, "atk": 3, "spd": 4, "spec": 10, "gold": 3, "rnd": 3, "tier": 1, "shop": 1,
                    "ability": "Filth", "desc": "[ROUND]: Every 3rd round gain spec HP."},
        "Turtle": {"hp": 65, "atk": 2, "spd": 1, "spec": 12, "gold": 3, "rnd": 3, "tier": 1, "shop": 1,
                   "ability": "Heal Self", "desc": "[ROUND]: Gain spec HP every 2 rounds."},

        "Golem": {"hp": 110, "atk": 8, "spd": 2, "spec": 15, "gold": 3, "tier": 2, "shop": 2, "rnd": 1,
                  "ability": "Reinforce", "desc": "[START][GOLIATH]: Gain spec HP."},
        "Baby Rock": {"hp": 80, "atk": 6, "spd": 7, "spec": 15, "gold": 3, "rnd": 3, "tier": 1, "shop": 2,
                      "ability": "Heal Self", "desc": "[DAVID][OR][ROUND]: Gain spec HP."},
        "Paladin": {"hp": 130, "atk": 10, "spd": 5, "spec": 20, "gold": 3, "rnd": 3, "tier": 2, "shop": 2,
                    "ability": "Heal Self", "desc": "[ROUND]: Heals for spec HP every 3rd round."},

        "Rat King": {"hp": 220, "atk": 12, "spd": 6, "spec": 40, "gold": 3, "rnd": 1, "tier": 3, "shop": 3,
                     "ability": "Unite", "desc": "[START]: If 'Fat Rat' is in team, gain spec HP."},
        "King's Guard": {"hp": 250, "atk": 15, "spd": 4, "spec": 30, "gold": 3, "rnd": 1, "tier": 3, "shop": 3,
                         "ability": "Heal Self", "desc": "[VICTIM][OR][CHANCE]: Gain spec HP."},
        "STEVE": {"hp": 400, "atk": 10, "spd": 3, "spec": 50, "gold": 3, "rnd": 5, "tier": 3, "shop": 3,
                  "ability": "Heal Self", "desc": "[START][ROUND]: Heals for spec HP every 5 rounds."},
    },
    Role.DPS: {
        "Fire Spirit": {"hp": 40, "atk": 12, "spd": 3, "spec": 10, "gold": 3, "rnd": 2, "tier": 1, "shop": 1,
                        "ability": "Tick", "desc": "[START][ROUND]: Burn target for spec HP every 2 rounds."},
        "Pebble thrower": {"hp": 35, "atk": 10, "spd": 5, "spec": 12, "gold": 3, "rnd": 1, "tier": 1, "shop": 1,
                           "ability": "First Strike", "desc": "[START]: Strike a target before the fight begins."},
        "Mouse": {"hp": 45, "atk": 5, "spd": 8, "spec": 6, "gold": 3, "rnd": 2, "tier": 1, "shop": 1,
                  "ability": "Pack", "desc": "[ROUND]: Gain spec Atk for every unit with the same name."},

        "Jock": {"hp": 80, "atk": 18, "spd": 4, "spec": 10, "gold": 3, "rnd": 1, "tier": 2, "shop": 2,
                 "ability": "Bolster", "desc": "[BULLY][GOLIATH]: Gain spec Atk."},
        "Archer": {"hp": 70, "atk": 22, "spd": 7, "spec": 15, "gold": 3, "rnd": 1, "tier": 2, "shop": 2,
                   "ability": "Double Shot", "desc": "[START]: Shoot twice, second shot does bonus spec damage, at the beginning of the battle."},
        "Wolf": {"hp": 90, "atk": 15, "spd": 6, "spec": 10, "gold": 3, "rnd": 2, "tier": 2, "shop": 2,
                 "ability": "Pack", "desc": "[ROUND]: Gain spec Atk per unit with the same name, every 2 rounds."},

        "Snake": {"hp": 140, "atk": 20, "spd": 9, "spec": 25, "gold": 3, "rnd": 2, "tier": 3, "shop": 3,
                  "ability": "Tick", "desc": "[START][ROUND]: Poison target for spec HP every 2 rounds."},
        "King's Knight": {"hp": 160, "atk": 45, "spd": 7, "spec": 30, "gold": 3, "rnd": 2, "tier": 3, "shop": 3,
                          "ability": "Unfair Fight", "desc": "[VICTIM][OR][CHANCE]: Gain spec Atk."},
        "Dragon": {"hp": 300, "atk": 35, "spd": 5, "spec": 50, "gold": 3, "rnd": 1, "tier": 3, "shop": 3,
                   "ability": "Aura", "desc": "[START]: Cut all enemy health in half at the start of the battle."},
    }
}

CUSTOM_TEAMS = {
"starter_team": [
    (Role.TANK, "Golem"),
    (Role.DPS, "Archer")
],
"mini_boss": [
    (Role.TANK, "Golem"),
    (Role.DPS, "Archer")
],
"playa": [
    (Role.TANK, "Golem", 3),
    (Role.TANK, "Golem", 1),
],
"final_boss": [
    (Role.TANK, "STEVE", 3),          # The ultimate wall (lvl 3)
    (Role.TANK, "King's Guard", 3),   # Massive self-healer (lvl 3)
    (Role.DPS, "Dragon", 2),          # Turn 1: Halves player health (lvl 2)
    (Role.DPS, "King's Knight", 3),   # High precision damage (lvl 3)
    (Role.DPS, "Snake", 3)            # Constant poison pressure (lvl 3)
],
"Dev_Team": [
    (Role.TANK, "STEVE", 3),
    (Role.TANK, "STEVE", 3),
    (Role.TANK, "STEVE", 3),
    (Role.DPS, "Dragon", 3),
    (Role.DPS, "Dragon", 3)
],
}

# endregion
# region GAME LOGIC
class Unit:
    def __init__(self, role: Role, unit_name: str, tag= "Neutral"):
        # Look up the specific stats based on Role AND Name
        stats = UNIT_DATA[role].get(unit_name, {"hp": 10, "atk": 1, "spd": 5, "gold": 3, "rnd": 1, "spec": 0}) # Default stats if name not found

        self.name = unit_name
        self.role = role
        self.hp = stats["hp"]
        self.max_hp = stats["hp"]
        self.atk = stats["atk"]
        self.spd = stats["spd"]
        self.spec = stats["spec"]
        self.ability = stats.get("ability", "None")
        self.desc = stats.get("desc", "No ability.")
        self.rnd = stats["rnd"]
        self.gold = stats["gold"]
        self.tier = stats["tier"]
        self.lvl = 1
        self.tag = tag
        self.is_alive = True
        self.locked = False
        self.apply_level_stats()

    def apply_level_stats(self):
        if self.lvl > 1:
            # Using 1.5 multiplier per level
            self.max_hp = int(self.max_hp * (1.5 ** (self.lvl - 1)))
            self.hp = self.max_hp
            self.atk += 5 * (self.lvl - 1)

        if self.tag == "MINI-BOSS":
            self.max_hp *= 1.25
            self.hp = self.max_hp
            self.atk += 5

        if self.tag == "BOSS":
            self.max_hp *= 2.5
            self.hp = self.max_hp
            self.atk += 10

    def attack(self, target, custom_dmg=None):
        if not self.is_alive or not target.is_alive:
            return

        damage = custom_dmg if custom_dmg is not None else self.atk 
        target.hp -= damage
        print(f"[{self.tag}]({self.lvl}) {color.BOLD}{self.name}{color.END} hits [{target.tag}]({target.lvl}) {color.BOLD}{target.name}{color.END} for {color.RED}{damage}{color.END}! ({color.GREEN}{max(target.hp,0)}/{target.max_hp} HP left{color.END})")

        if target.hp <= 0:
            target.hp = 0
            target.is_alive = False
            print(f"--- [{target.tag}] {color.BOLD}{target.name}{color.END} has been {color.YELLOW}defeated{color.END}! ---")
            time.sleep(.3)

    def __repr__(self):
        status = "ALIVE" if self.is_alive else "DEAD"
        return f"[{self.tag}] {self.name} ({self.hp} HP) - {status}"
#region Abilities
# Define the actual logic functions first
def heal_self(user, target, friends, foes):
    # Uses spec as the healing amount
    heal_amt = user.spec
    user.hp = min(user.hp + heal_amt, user.max_hp)
    print(f"✨ [{user.tag}] {color.BOLD}{user.name}{color.END} heals for {color.GREEN}{heal_amt} HP{color.END}! ({color.GREEN}{user.hp}/{user.max_hp}{color.END} HP)")

def harden_mud(user, target, friends, foes):
    # Gain 'spec' HP for each teammate
    bonus = (len(friends) - 1) * user.spec
    user.max_hp += bonus
    user.hp += bonus
    print(f"🟫 [{user.tag}] {color.BOLD}{user.name}{color.END} hardens mud! Gained {color.GREEN}{bonus} max HP{color.END} from teammates.")

def filth_or_reinforce(user, target, friends, foes):
    # Flat HP boost based on spec
    user.max_hp += user.spec
    user.hp += user.spec
    print(f"🛡️ [{user.tag}] {color.BOLD}{user.name}{color.END} uses {color.PURPLE}{user.ability}{color.END} to gain {color.GREEN}{user.spec} max HP!{color.END}")

def pack_logic(user, target, friends, foes):
    # Gain 'spec' Atk for every unit with the same name
    count = sum(1 for ally in friends if ally.name == user.name)
    bonus = count * user.spec if count != 1 else 0
    user.atk += bonus
    print(f"🐾 [{user.tag}] {color.BOLD}{user.name}{color.END} pack bonus: {color.RED}+{bonus} ATK{color.END} (Count: {count})!")

def tick_damage(user, target, friends, foes):
    # Direct damage based on spec (Pebble Thrower, Snake, etc.)
    target.hp -= user.spec
    print(f"💥 [{user.tag}] {color.BOLD}{user.name}{color.END}'s {color.PURPLE}{user.ability}{color.END} deals {color.RED}{user.spec} direct damage{color.END} to [{target.tag}] {color.BOLD}{target.name}{color.END}!")

def unite_logic(user, target, friends, foes):
    # Gain 'spec' HP if 'Fat Rat' is present
    if any(ally.name == "Fat Rat" for ally in friends):
        user.max_hp += user.spec
        user.hp += user.spec
        print(f"👑 [{user.tag}] {color.BOLD}{user.name}{color.END} unites with the Fat Rat for {color.GREEN}+{user.spec} HP{color.END}!")

def stat_boost_ability(user, target, friends, foes):
    # Boost ATK by spec (Jock, Kings Knight, etc.)
    user.atk += user.spec
    print(f"⚔️ [{user.tag}] {color.BOLD}{user.name}{color.END} uses {color.YELLOW}{user.ability}{color.END} for +{color.RED}{user.spec} ATK{color.END}!")

def dragon_aura(user, target, friends, foes):
    # Spec acts as the percentage of health to REMOVE (e.g., 30 = 30% reduction)
    print(f"🐲 [{user.tag}] {color.BOLD}{user.name}{color.END} releases a {color.PURPLE}terrifying Aura{color.END}!")
    multiplier = user.spec / 100
    for enemy in foes:
        dmg = int(enemy.hp * multiplier)
        enemy.hp = max(1, enemy.hp - dmg)
        print(f"  [{enemy.tag}] {color.BOLD}{enemy.name}{color.END} lost {color.RED}{dmg}{color.END} {color.GREEN}HP{color.END}!")

def double_shot(user, target, friends, foes):
    print(f"🏹 [{user.tag}] {color.BOLD}{user.name}{color.END} fires a {color.PURPLE}Double Shot!{color.END}")
    user.attack(target) # Normal shot
    if target.is_alive:
        # Second shot uses 'spec' as bonus damage
        bonus_dmg = user.atk + user.spec
        user.attack(target, bonus_dmg)

def group_heal(user, target, friends, foes):
    for ally in friends:
        if ally.is_alive:
            ally.hp = min(ally.hp + user.spec, ally.max_hp)
    print(f"🌟 [{user.tag}] {color.BOLD}{user.name}{color.END} healed the whole team for {color.BLUE}{user.spec}{color.END}!")

def fireball(user, target, friends, foes):
    user.spec = int(user.atk * 1.5)
    print(f"🔥 [{user.tag}] {color.BOLD}{user.name}{color.END} casts {color.YELLOW}{user.ability}{color.END} on everyone!")
    for enemy in foes:
        # Use the custom damage override!
        user.attack(enemy, user.spec)

# Map the strings from UNIT_DATA to these functions
ABILITY_MAP = {
    "Heal Self": heal_self,
    "Harden Mud": harden_mud,
    "Filth": filth_or_reinforce,
    "Reinforce": filth_or_reinforce,
    "Pack": pack_logic,
    "Tick": tick_damage,
    "Unite": unite_logic,
    "Bolster": stat_boost_ability,
    "Unfair Fight": stat_boost_ability,
    "Aura": dragon_aura,
    "First Strike": tick_damage,
    "Double Shot": double_shot
}
#endregion
#region Triggers
TRIGGERS = {
    "[CHANCE]": lambda unit, target, rnd: random.random() < (0.25 + ((unit.tier - 1) * 0.10)),
    "[ROUND]":  lambda unit, target, rnd: rnd % unit.rnd == 0,
    "[DAVID]":  lambda unit, target, rnd: unit.tier < target.tier,
    "[GOLIATH]":lambda unit, target, rnd: unit.tier > target.tier,
    "[EQUALS]": lambda unit, target, rnd: unit.tier == target.tier,
    "[BULLY]":  lambda unit, target, rnd: unit.atk >= target.atk,
    "[VICTIM]": lambda unit, target, rnd: unit.atk <= target.atk,
    # "[ELITE]":  lambda unit, rnd: unit.tier >= 4,
}
TRIG_DESC = {
    "[OR]": "Only one condition needs to be met.",
    "[CHANCE]": "Triggers by chance.",
    "[START]":  "Triggers immediately when the battle begins.",
    "[ROUND]":  "Triggers every number of rounds.",
    "[DAVID]":  "Triggers when unit's tier is lower than the target.",
    "[GOLIATH]":  "Triggers when unit's tier is higher than the target.",
    "[EQUALS]":  "Triggers when unit's tier is equal to the target.",
    "[BULLY]":  "Triggers when unit's attack is higher than the target.",
    "[VICTIM]":  "Triggers when unit's attack is lower than the target.",

}
#endregion
# region Colors
class color:
   PURPLE = '\033[95m'
   CYAN = '\033[96m'
   DARKCYAN = '\033[36m'
   BLUE = '\033[94m'
   GREEN = '\033[92m'
   YELLOW = '\033[93m'
   RED = '\033[91m'
   BOLD = '\033[1m'
   UNDERLINE = '\033[4m'
   END = '\033[0m'

#endregion
class Autobattler:
    def __init__(self):
        self.gold = 0  # Starting gold
        self.r_cost = 0
        self.interest_cap = 1
        self.shop_size = 3
        self.shop_options = self.spawn_team(self.shop_size, None)
        self.shop_tier = 1
        self.upgrade_cost = 1

#region SUB_FUNCTIONS
    def spawn_single(self, tag="Neutral", tier=None, level=1):
        # 1. Pick a random Role (from your Role Enum)
        role = random.choice(list(Role))
        # 1. Get all units in this role
        role_units = UNIT_DATA[role]
        if tier is not None:
            # 2. Filter units: only keep ones where their "shop" value <= current tier
            valid_names = [
                name for name, data in role_units.items()
                if data.get("shop", 1) <= tier
            ]
            # Fallback in case no units match
            name = random.choice(valid_names) if valid_names else random.choice(list(role_units.keys()))
            new_single = Unit(role, name, tag)
            if level > 2 and random.random() < 0.20:
                new_single.lvl = max(1, random.randint(1, level))
                new_single.apply_level_stats()
        else:
            name = random.choice(list(role_units.keys()))
            new_single = Unit(role, name, tag)

        # 3. Create and return just ONE unit
        return new_single

    def spawn_team(self, size: int = 0, tag="Neutral", custom_team=None, tier=None, level=1):
        if custom_team is not None:
            new_team = []
            for role, name, lv in custom_team:
                u = Unit(role, name, tag)
                u.lvl = lv
                u.apply_level_stats()
                new_team.append(u)
            return new_team

        # For random teams, level acts as the 'max possible level'
        return [self.spawn_single(tag, tier=tier, level=level) for _ in range(size)]

    def team_up(self, player_team):
        # Count how many of each unit name is in team
        counts = Counter((u.name, u.lvl) for u in player_team)

        for (name, lvl), count in counts.items():
            if count >= 3:
                print("\n")
                print(f"Triple found! [{name}] Level {lvl} -> {lvl + 1}!!!")

                # Collect only units that match both Name and Level
                matches = [u for u in player_team if u.name == name and u.lvl == lvl]

                # Upgrade the first one's stats
                main_unit = matches[0]
                main_unit.lvl += 1
                main_unit.apply_level_stats()
                # Remove the other two from the original team list
                player_team.remove(matches[1])
                player_team.remove(matches[2])

                time.sleep(2)
                print("\n")
                break

    def sell_shop(self, player_team):
        while True:
            if not player_team:
                print("No one to sell.")
                time.sleep(1)
                break
            print("\n---SELL Menu---")
            for i, unit in enumerate(player_team, 1):
                print(f"{i}. [lvl {unit.lvl}] {color.BOLD}{unit.name}{color.END} is {unit.gold} gold!")
            sell_choice = input(f"Select a unit to sell (0-{len(player_team)}): ")
            if not sell_choice.isdigit():
                print("type a number")
                time.sleep(.3)

                continue
            idx = int(sell_choice)
            if idx == 0:
                break

            if not (1 <= idx <= len(player_team)):
                print("Invalid choice!")
                continue


            # Define exactly which unit we are looking at based on input
            target_unit = player_team[idx - 1]

            print("\n--INFO--")
            # Use target_unit instead of unit
            print(
                f"lvl: {color.BLUE}{target_unit.lvl}{color.END} \n{color.BOLD}{target_unit.name}{color.END}: {color.YELLOW}{target_unit.gold}{color.END}g \nHP:{color.GREEN}{target_unit.hp}{color.END} ATK:{color.RED}{target_unit.atk}{color.END} \nAbility:{color.PURPLE}{target_unit.ability} \nPower:{color.CYAN}{target_unit.spec}{color.END} \nDescription:{target_unit.desc}")

            con_choice = input("Confirm?(y/n)").strip().lower()
            if con_choice == "y":
                # Use the already identified target_unit
                player_team.pop(idx - 1)
                price = int(target_unit.gold / 2)
                self.gold += price
                print(f"Sold {target_unit.name} for {price} gold!")
                print(f"your team is {len(player_team)} people strong!")
                time.sleep(1)
            elif con_choice == "n":
                continue
            else:
                print("Invalid choice!")
                continue

    def calculate_interest(self):
        base_income = self.gold + 5
        pre_interest = base_income // 10
        # Use self.interest_divisor to look at the current "step"
        interest = (base_income + pre_interest) // 10

        notification = ""  # Default empty message

        # If we hit the cap, grow the requirement for next time
        if interest >= self.interest_cap:
            # Save the change to 'self' so it persists!
            self.interest_cap += 1
            next_milestone = (interest + 1) * 10
            notification = f"💰 Interest: +{interest} gold! (Next milestone: {next_milestone}g)"
        elif self.interest_cap > 1:
            self.interest_cap -= 1

        # Standard cap to keep gold from exploding
        interest = min(interest, 5)

        return interest, notification

    def auto_restock(self, current_options):
        pool = []
        for role in UNIT_DATA:
            for name, stats in UNIT_DATA[role].items():
                if stats["shop"] <= self.shop_tier:
                    pool.append((role, name))

        new_options = []
        for unit in current_options:
            # If the unit is locked (and exists), KEEP it
            if unit and unit.locked:
                new_options.append(unit)
            else:
                # Spawn a fresh unit FROM THE FILTERED POOL
                role, name = random.choice(pool)
                new_unit = Unit(role, name)

                # Check for "Bonus Level" chance
                unit_base_shop = UNIT_DATA[role][name]["shop"]

                if unit_base_shop < self.shop_tier:
                    chance = 0.15 + ((self.shop_tier - 1) * 0.05)
                    if random.random() < chance:

                        new_unit.lvl = 1 + random.randint(0, max(0, self.shop_tier - 2))
                        new_unit.apply_level_stats()
                new_options.append(new_unit)
        return new_options

    def upgrade_shop(self):
        if self.gold >= self.upgrade_cost:
            self.gold -= self.upgrade_cost
            self.shop_tier += 1
            self.upgrade_cost += 5  # Each level gets more expensive
            print(f"⏫ Shop Upgraded to Tier {color.PURPLE}{self.shop_tier}{color.END}!")
            time.sleep(.3)
        else:
            print(f"Not enough {color.YELLOW}gold{color.END} to upgrade!")
            time.sleep(.3)

    def refresh_shop(self, current_options):
        if self.gold < self.r_cost:
            print(f"Not enough {color.YELLOW}gold{color.END}!")
            time.sleep(.3)
            return current_options

        self.gold -= self.r_cost
        self.r_cost += 1
        new_options = self.auto_restock(current_options)

        print(f"{color.BOLD}Shop Refreshed{color.END}! Locked units stayed.")
        return new_options

    def buy_unit(self, idx, p_team):
        if self.shop_options[idx - 1] ==None:
            print("sorry")
        else:
            bought_unit = self.shop_options[idx - 1]
            self.gold -= bought_unit.gold

            bought_unit.tag = p_team[0].tag if p_team else "Player"
            p_team.append(bought_unit)
            print(f"Purchased {color.BOLD}{bought_unit.name}{color.END}! for {color.YELLOW}{bought_unit.gold}{color.END}, {color.YELLOW}{self.gold} gold{color.END} remaining")
            print(f"your team is {color.BOLD}{len(p_team)}{color.END} people strong!")
            self.shop_options[idx - 1] = None
            time.sleep(2)

    @staticmethod
    def info_shop():
        while True:
            print("\n")
            print("Ability Triggers:")
            for key, desc in TRIG_DESC.items():
                print(f"{key}: {desc}")
            print("3 same level UNITS = 1 Stronger UNIT")
            info_choice = input(f"when you're done enter 0: ")
            if not info_choice.isdigit():
                print("type 0 😠 ")
                time.sleep(.3)

                continue
            idx = int(info_choice)
            if idx == 0:
                print("Good bye!")
                time.sleep(.5)
                break
    @staticmethod
    def speed_sort(player_team: Unit, opponent_team: Unit):
        all_units = player_team + opponent_team
        turn_order = sorted(all_units, key=lambda u: u.spd, reverse=True)
        return turn_order

    @staticmethod
    def intro():
        print(f" --{color.BOLD}WELCOME TO AUTO-RUMBLE{color.END}!!!-- ")
        time.sleep(.6)
        print(f"\n --YOUR TASK IS TO {color.PURPLE}DEFEAT THE BOSS{color.END} AT {color.BOLD}LEVEL 30{color.END}!!!-- ")
        time.sleep(2)
        print(f"\n --YOU'LL ENTER THE SHOP WITH {color.BOLD}3{color.END} UNITS!!!-- ")
        time.sleep(1.6)
        print(f"\n --{color.BOLD}BUY MORE TO PREPARE{color.END}!!!-- ")
        time.sleep(1)
        print(f"\n --{color.BOLD}GOOD LUCK{color.END}!!!-- ")
        time.sleep(.6)

    @staticmethod
    def battle_intro(player_team, enemy_team):
        print("\n [PLAYER TEAM]")
        for unit in player_team:
            print(f"[{color.GREEN}{unit.tag}{color.END}] (lvl:{unit.lvl}) {color.BOLD}{unit.name}{color.END}: hp: {color.GREEN}{unit.hp}{color.END} atk: {color.RED}{unit.atk}{color.END}")
            time.sleep(.3)

        print("\n [ENEMY TEAM]")
        for unit in enemy_team:
            print(f"[{color.RED}{unit.tag}{color.END}] (lvl:{unit.lvl}) {color.BOLD}{unit.name}{color.END}: hp: {color.GREEN}{unit.hp}{color.END} atk: {color.RED}{unit.atk}{color.END}")
            time.sleep(.6)

    def start_abilities(self, player_team, enemy_team):
        start_order = self.speed_sort(player_team, enemy_team)

        for unit in start_order:
            if not unit.is_alive: continue
            targets = enemy_team if unit in player_team else player_team
            allies = player_team if unit in player_team else enemy_team
            living_targets = [u for u in targets if u.is_alive]
            living_allies = [u for u in allies if u.is_alive]

            if not living_targets or not living_allies: continue

            target = random.choice(living_targets)  # Random targeting
            ability_func = ABILITY_MAP.get(unit.ability)
            ability_trigger = False

            if "[START]" in unit.desc:
                # Run the specific logic for this keyword
                if ability_func:
                    ability_trigger = True
                # Execute the Result
            if ability_trigger and ability_func:
                ability_func(unit, target, living_allies, living_targets)
                time.sleep(1.5)

    @staticmethod
    def check_ability(attacker, target, round_count):
        # Get all triggers present in this unit's description
        active_keys = [k for k in TRIGGERS if k in attacker.desc]
        desc = attacker.desc

        if not active_keys:
            return False

        if "[START]" in desc and round_count > 1:
            return False

        results = [TRIGGERS[k](attacker, target, round_count) for k in active_keys]

        return any(results) if "[OR]" in desc else all(results)

    #endregion
    def open_shop(self, player_team):
        max_size = 5
        base_income = 5
        interest, interest_notif  = self.calculate_interest()
        self.gold += (base_income + interest)
        options = self.shop_options

        while True:

            # self.team_up(player_team)
            print(f"\n {color.BOLD}Welcome to the Shop{color.BOLD} ({color.PURPLE}tier - {self.shop_tier}{color.END}) - you have {color.YELLOW}{self.gold} gold{color.BOLD}{color.END}. {interest_notif}")


            for i, unit in enumerate(options, 1):
                if unit:
                    lock_status = f"{color.BOLD}[L]{color.END}" if unit.locked else ""
                    print(f"{i}. lvl:{unit.lvl} {color.BOLD}{unit.name}{color.END}{lock_status} cost {color.YELLOW}{unit.gold} gold{color.END}!")
                else:
                    print(f"{i}. {color.BOLD}[ SOLD ]{color.END}")
            print(f"{color.BOLD}{len(player_team)}{color.END} is the current team size!")

            choice = input(f"{color.BOLD}Buy{color.END}({color.BOLD}1-{self.shop_size}{color.END}),({color.BOLD}S{color.END})ell,({color.BOLD}L{color.END})ock,({color.BOLD}U{color.END})pgrade:{self.upgrade_cost},({color.BOLD}R{color.END})eroll:{self.r_cost},({color.BOLD}I{color.END})nfo, or ({color.BOLD}0{color.END}) Exit: ").strip().lower()



            if choice == "s":
                self.sell_shop(player_team)
                continue
            elif choice == "l":
                idx_input = input(f"Which slot to {color.BOLD}lock/unlock{color.END}? (1-{self.shop_size}): ")

                if idx_input.isdigit():
                    idx = int(idx_input)
                    if 0 < idx <= len(options):
                        unit = options[idx - 1]
                        # The 'not' operator flips True to False and vice versa
                        if unit:
                            unit.locked = not unit.locked
                            status = "LOCKED" if unit.locked else "UNLOCKED"
                            print(f"{unit.name} is now {status}!")
                        else:
                            print("Nothing there to lock!")
                            time.sleep(.3)

                continue
            elif choice == "u":
                self.upgrade_shop()
                continue
            elif choice == "r":
                fresh_units = self.refresh_shop(self.shop_options)
                # Only update if the reroll actually happened (not None)
                if fresh_units:
                    self.shop_options = fresh_units
                    options = self.shop_options
                continue
            elif choice == "i":
                self.info_shop()
                continue

            # Check for Invalid Input (Guard)
            elif not choice.isdigit():
                print(f"{color.BOLD}Type a valid number bruh{color.BOLD}")
                time.sleep(.3)
                continue

            idx = int(choice)
            if idx == 0:
                print(f"{color.BOLD}Good bye!{color.END}")
                time.sleep(1)
                break  # Player chose to leave

            if not (idx <= len(options)):
                print(f"{color.BOLD}Invalid choice!{color.END}")
                time.sleep(.3)
                continue

                # Check for Team Full (Guard)
            if len(player_team) >= max_size:
                print(f"{color.BOLD}Team full{color.END}! Sell someone first.")
                time.sleep(2)
                continue

            # Check for Gold (Guard)
            unit_to_buy = options[idx - 1]
            if unit_to_buy is None:
                print(f"{color.BOLD}That slot is empty!{color.END}")
                time.sleep(.3)
                continue

            if self.gold < unit_to_buy.gold:
                print(f"{color.BOLD}Not enough {color.YELLOW}gold{color.END}!{color.END}")
                time.sleep(2)
                continue

            # --- SUCCESS LOGIC ---
            print("\n")
            print("--INFO--")
            print(f"LVL:{unit_to_buy.lvl} {unit_to_buy.name}: {unit_to_buy.gold}g \nHP:{unit_to_buy.hp} ATK:{unit_to_buy.atk} \nAbility:{unit_to_buy.ability} Special:{unit_to_buy.spec} \nDescription:{unit_to_buy.desc}")
            con_choice = input(f"Confirm?({color.BOLD}y/n{color.END})").strip().lower()
            if con_choice == "y":
                self.buy_unit(idx, player_team)
                self.team_up(player_team)
            elif con_choice == "n":
                continue
            else:
                print("Invalid choice!")
                continue

    def run_battle(self, player_team, enemy_team):
        print("\n--- INITIATING... ---")
        self.battle_intro(player_team, enemy_team)
        print(f"\n--- {color.BOLD}BATTLE START!{color.END} ---")
        self.start_abilities(player_team,enemy_team)

        round_count = 1

        while any(u.is_alive for u in player_team) and any(u.is_alive for u in enemy_team):
            print(f"\n--- {color.BOLD}ROUND {round_count}{color.END} ---")

            # Determine turn order for this round
            turn_order = self.speed_sort(player_team, enemy_team)

            for attacker in turn_order:
                if not attacker.is_alive: continue

                # Select target from the opposing team
                targets = enemy_team if attacker in player_team else player_team
                allies = player_team if attacker in player_team else enemy_team
                living_targets = [u for u in targets if u.is_alive]
                living_allies = [u for u in allies if u.is_alive]

                if not living_targets or not living_allies: continue

                target = random.choice(living_targets)  # Random targeting
                ability_func = ABILITY_MAP.get(attacker.ability)
                ability_trigger = self.check_ability(attacker, target, round_count)

                if ability_trigger and ability_func:
                    ability_func(attacker, target, living_allies, living_targets)
                    time.sleep(1.5)
                else:
                    # Default: No keyword matched or the roll failed
                    attacker.attack(target)
                    time.sleep(0.7)

            round_count += 1
            if round_count > 100: break

        if any(u.is_alive for u in player_team):
            print(f"\n{color.YELLOW}VICTORY{color.END}! Your team won.")
            return True
        else:
            print(f"\n{color.BLUE}DEFEAT!{color.END} The enemies were too strong.")
            return False
# endregion

# region GAME
# Generate enemy squad
game = Autobattler()
fight = game.run_battle
spawn = game.spawn_team
player_active = str(input(f"Start the game? ({color.BOLD}y/n{color.END}): "))
player_alive = False
wins = 0

if player_active == "y":
    player_alive = True
    player = spawn(3, f"{color.GREEN}PLAYER{color.END}", tier=1)
elif  player_active == "67":   
    player = spawn(tag="DEV", custom_team=CUSTOM_TEAMS["Dev_Team"])
    player_alive = True
else:
    print("I see how it is... ")
    while True:
        print("😭")
        time.sleep(.5)  


game.intro()

while player_alive:

    game.shop_options = game.auto_restock(game.shop_options)
    game.open_shop(player)
    current_tier = min((wins // 5) + 1, 4)  # Increases tier every 5 wins

    # --- ENEMY SPAWNING LOGIC ---
    if wins + 1 == 30:
        # Final Boss Level
        print(f"!!! {color.BOLD}FINAL BOSS CHALLENGE{color.END} !!!")
        enemy = spawn(tag=f"{color.DARKCYAN}BOSS{color.END}", custom_team=CUSTOM_TEAMS["final_boss"])
    elif (wins + 1) % 5 == 0:
        # Mini-Boss every 5th stage (5, 10, 15, 20, 25)
        print(f"!!! {color.BOLD}MINI-BOSS ENCOUNTER{color.END} !!!")
        if wins < 8:
            enemy = spawn(random.randint(3, 5), tier=1,tag=f"{color.CYAN}MINI-BOSS{color.END}",)
        if wins < 16 and wins > 8:
            enemy = spawn(random.randint(3, 5), tier=random.randint(1,2),tag=f"{color.CYAN}MINI-BOSS{color.END}",)
        if wins < 24 and wins > 16:
            enemy = spawn(random.randint(3, 5), tier=2,tag=f"{color.CYAN}MINI-BOSS{color.END}",) 
        if wins > 24:
            enemy = spawn(random.randint(3, 5), tier=random.randint(2,3),tag=f"{color.CYAN}MINI-BOSS{color.END}",)
    else:
        # Standard Random Battle
        lvl_diff = int(wins // 10) + 1
        if wins < 8:
            enemy = spawn(random.randint(1, 3), f"{color.RED}ENEMY{color.END}", tier=1,level=lvl_diff)
        if wins < 16 and wins > 8:
            enemy = spawn(random.randint(2, 4), f"{color.RED}ENEMY{color.END}", tier=random.randint(1,2),level=lvl_diff)
        if wins < 24 and wins > 16:
            enemy = spawn(random.randint(3, 5), f"{color.RED}ENEMY{color.END}", tier=2,level=lvl_diff) 
        if wins > 24:
            enemy = spawn(random.randint(4, 5), f"{color.RED}ENEMY{color.END}", tier=random.randint(2,3),level=lvl_diff)

    print(f"\n========== {color.BOLD}STAGE {wins + 1}{color.END} ==========")
    won_battle = fight(player, enemy)

    if won_battle:
        wins += 1
        print(f"Current Win Streak: {wins}")

        # Check for Game Victory
        if wins == 30:
            print(f"\n{color.YELLOW}CONGRATULATIONS!{color.END} You defeated the Boss and won the game!")
            player_alive = False
    else:
        count = 0
        for unit in player:
            count += 1
        if count == 0:
                print("Well... of course you lost, you sold everyone! \n")
            
        print(f"{color.RED}Game Over!{color.BOLD} You survived {wins} stages.{color.END}")
        player_alive = False

print("\n")
# endregion
