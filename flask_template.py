from flask import Flask, render_template, jsonify

app = Flask(__name__)

data = [
  {
    "name": "Pink Dream",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 08:01",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Canace",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 08:01",
    "itemType": "Trekker",
    "star": 4
  },
  {
    "name": "Sunny Breeze",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 08:01",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Elysium",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 08:01",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Indigo Sunset",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 08:01",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Sweet Creek",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 08:01",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Brave the Wind",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 08:01",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Brave the Wind",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 08:01",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Eclipse",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 08:01",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Sunny Breeze",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 08:01",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Scorching Night's End",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 08:01",
    "itemType": "Disc",
    "star": 4
  },
  {
    "name": "Flora",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 08:01",
    "itemType": "Trekker",
    "star": 4
  },
  {
    "name": "Fortitude",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 08:01",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Grand Feast",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 08:01",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Homeward Path",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 08:01",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Starlit Hope",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 08:01",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Eclipse",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 08:01",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Crisp Morning",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 08:01",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Pink Dream",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 08:01",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Bubbles",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 08:01",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Fortitude",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 08:00",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Nanoha",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 08:00",
    "itemType": "Trekker",
    "star": 5
  },
  {
    "name": "Lonely Dunes",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 08:00",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Canace",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 08:00",
    "itemType": "Trekker",
    "star": 4
  },
  {
    "name": "Springseek Coronis",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 08:00",
    "itemType": "Trekker",
    "star": 5
  },
  {
    "name": "Sunny Breeze",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 08:00",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Teresa",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 08:00",
    "itemType": "Trekker",
    "star": 4
  },
  {
    "name": "Kasimira",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 08:00",
    "itemType": "Trekker",
    "star": 4
  },
  {
    "name": "Lonely Dunes",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 08:00",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Starlit Hope",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 08:00",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Bubbles",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:59",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Indigo Sunset",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:59",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Indigo Sunset",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:59",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Good Night",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:59",
    "itemType": "Disc",
    "star": 4
  },
  {
    "name": "Fortitude",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:59",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Fortitude",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:59",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Whoopla",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:59",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Jingtin",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:59",
    "itemType": "Trekker",
    "star": 4
  },
  {
    "name": "Indigo Sunset",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:59",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Whoopla",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:59",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Bubbles",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:59",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Starlit Hope",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:59",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Grand Feast",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:59",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Whoopla",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:59",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Brave the Wind",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:59",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Jinglin",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:59",
    "itemType": "Trekker",
    "star": 4
  },
  {
    "name": "Brave the Wind",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:59",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Auspicious Glow",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:59",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Whoopla",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:59",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Grand Feast",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:59",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Brave the Wind",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:59",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Elysium",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:59",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Elysium",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:59",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Crisp Morning",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:59",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Sweet Creek",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:59",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Minova",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:59",
    "itemType": "Trekker",
    "star": 5
  },
  {
    "name": "Fortitude",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:59",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Brave the Wind",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:59",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Scorching Night's End",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:59",
    "itemType": "Disc",
    "star": 4
  },
  {
    "name": "Lonely Dunes",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:59",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Canace",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:59",
    "itemType": "Trekker",
    "star": 4
  },
  {
    "name": "Crisp Morning",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:59",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Sweet Creek",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:59",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Crisp Morning",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:59",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Bubbles",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:59",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Starlit Hope",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:59",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Grand Feast",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:59",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Sweet Creek",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:59",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Eclipse",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:59",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Sunny Breeze",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:59",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Noya",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:59",
    "itemType": "Trekker",
    "star": 4
  },
  {
    "name": "Whoopla",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:59",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Starlit Hope",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:59",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Starlit Hope",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:59",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Eclipse",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:59",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Starlit Hope",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:59",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Sunny Breeze",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:59",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Indigo Sunset",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:59",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Indigo Sunset",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:59",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Bubbles",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:59",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Jingtin",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:58",
    "itemType": "Trekker",
    "star": 4
  },
  {
    "name": "Flare Frenzy",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:58",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Auspicious Glow",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:58",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Whoopla",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:58",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Lonely Dunes",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:58",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Homeward Path",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:58",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Good Night",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:58",
    "itemType": "Disc",
    "star": 4
  },
  {
    "name": "Bubbles",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:58",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Lonely Dunes",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:58",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Flare Frenzy",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:58",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Canace",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:58",
    "itemType": "Trekker",
    "star": 4
  },
  {
    "name": "Lonely Dunes",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:58",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Auspicious Glow",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:58",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Pink Dream",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:58",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Crisp Morning",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:58",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Sweet Creek",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:58",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Grand Feast",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:58",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Fortitude",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:58",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Elysium",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:58",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Sweet Creek",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/05 07:58",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Kasimira",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/04 02:44",
    "itemType": "Trekker",
    "star": 4
  },
  {
    "name": "Pink Dream",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/04 02:44",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Jingtin",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/04 02:44",
    "itemType": "Trekker",
    "star": 4
  },
  {
    "name": "Sunny Breeze",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/04 02:44",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Sweet Creek",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/04 02:44",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Pink Dream",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/04 02:44",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Bubbles",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/04 02:44",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Sunny Breeze",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/04 02:44",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Meow Rhythm",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/04 02:44",
    "itemType": "Disc",
    "star": 4
  },
  {
    "name": "Sunny Breeze",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/04 02:44",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Fortitude",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/04 02:43",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Grand Feast",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/04 02:43",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Canace",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/04 02:43",
    "itemType": "Trekker",
    "star": 4
  },
  {
    "name": "Brave the Wind",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/04 02:43",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Bubbles",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/04 02:43",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Sweet Creek",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/04 02:43",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Grand Feast",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/04 02:43",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Sunny Breeze",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/04 02:43",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Whoopla",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/04 02:43",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Sweet Creek",
    "banner": "Warmth Lingers, Longing Stirs",
    "time": "2026/02/04 02:43",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Elysium",
    "banner": "A Fateful Encounter",
    "time": "2026/01/27 12:06",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Lonely Dunes",
    "banner": "A Fateful Encounter",
    "time": "2026/01/27 12:06",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Cosette",
    "banner": "A Fateful Encounter",
    "time": "2026/01/27 12:06",
    "itemType": "Trekker",
    "star": 4
  },
  {
    "name": "Flare Frenzy",
    "banner": "A Fateful Encounter",
    "time": "2026/01/27 12:06",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Grand Feast",
    "banner": "A Fateful Encounter",
    "time": "2026/01/27 12:06",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Starlit Hope",
    "banner": "A Fateful Encounter",
    "time": "2026/01/27 12:06",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Delusion",
    "banner": "A Fateful Encounter",
    "time": "2026/01/27 12:06",
    "itemType": "Disc",
    "star": 4
  },
  {
    "name": "Bubbles",
    "banner": "A Fateful Encounter",
    "time": "2026/01/27 12:06",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Elysium",
    "banner": "A Fateful Encounter",
    "time": "2026/01/27 12:06",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Crisp Morning",
    "banner": "A Fateful Encounter",
    "time": "2026/01/27 12:06",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Brave the Wind",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:24",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Whoopla",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:24",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Cosette",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:24",
    "itemType": "Trekker",
    "star": 4
  },
  {
    "name": "Sunny Breeze",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:24",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Fortitude",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:24",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Grand Feast",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:24",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Emerald Dream",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:24",
    "itemType": "Disc",
    "star": 4
  },
  {
    "name": "Ridge",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:24",
    "itemType": "Trekker",
    "star": 4
  },
  {
    "name": "Whoopla",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:24",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Flare Frenzy",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:24",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Homeward Path",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:24",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Indigo Sunset",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:24",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Elysium",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:24",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Starlit Hope",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:24",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Grand Feast",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:24",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Homeward Path",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:24",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Pink Dream",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:24",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Ann",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:24",
    "itemType": "Trekker",
    "star": 4
  },
  {
    "name": "Flare Frenzy",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:24",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "The Knight's Smith",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:24",
    "itemType": "Disc",
    "star": 4
  },
  {
    "name": "Lonely Dunes",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:24",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Flare Frenzy",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:24",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Sweet Creek",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:24",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Sunny Breeze",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:24",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Bubbles",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:24",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Sweet Creek",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:24",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Whoopla",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:24",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Cosette",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:24",
    "itemType": "Trekker",
    "star": 4
  },
  {
    "name": "Sunny Breeze",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:24",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Elysium",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:24",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Fortitude",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:24",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Flare Frenzy",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:24",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Fortitude",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:24",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Whoopla",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:24",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Brave the Wind",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:24",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Crisp Morning",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:24",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Pink Dream",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:24",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Ridge",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:24",
    "itemType": "Trekker",
    "star": 4
  },
  {
    "name": "Tranquil Retreat",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:24",
    "itemType": "Disc",
    "star": 4
  },
  {
    "name": "Brave the Wind",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:24",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Elysium",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:24",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Eclipse",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:24",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Starlit Hope",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:24",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Jinglin",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:24",
    "itemType": "Trekker",
    "star": 4
  },
  {
    "name": "Scorching Night's End",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:24",
    "itemType": "Disc",
    "star": 4
  },
  {
    "name": "Lonely Dunes",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:24",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Bubbles",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:24",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Flare Frenzy",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:24",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Sweet Creek",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:24",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Sunny Breeze",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:24",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Auspicious Glow",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:22",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Homeward Path",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:22",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Auspicious Glow",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:22",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Ann",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:22",
    "itemType": "Trekker",
    "star": 4
  },
  {
    "name": "Firenze",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:22",
    "itemType": "Trekker",
    "star": 5
  },
  {
    "name": "Starlit Hope",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:22",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Lonely Dunes",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:22",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Starlit Hope",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:22",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Starlit Hope",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:22",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Homeward Path",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:22",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Auspicious Glow",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:21",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Fortitude",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:21",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Cosette",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:21",
    "itemType": "Trekker",
    "star": 4
  },
  {
    "name": "Starlit Hope",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:21",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Lonely Dunes",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:21",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Pink Dream",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:21",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Lonely Dunes",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:21",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Whoopla",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:21",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Indigo Sunset",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:21",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Sweet Creek",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:21",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Indigo Sunset",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:21",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Starlit Hope",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:21",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Ridge",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:21",
    "itemType": "Trekker",
    "star": 4
  },
  {
    "name": "Grand Feast",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:21",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Bubbles",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:21",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Brave the Wind",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:21",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Starlit Hope",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:21",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Crisp Morning",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:21",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Whoopla",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:21",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Cage of Roses",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:21",
    "itemType": "Disc",
    "star": 4
  },
  {
    "name": "Eclipse",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:21",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Eclipse",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:21",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Iris",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:21",
    "itemType": "Trekker",
    "star": 4
  },
  {
    "name": "Whoopla",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:21",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Eclipse",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:21",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Auspicious Glow",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:21",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Starlit Hope",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:21",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Indigo Sunset",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:21",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Whoopla",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:21",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Noya",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:21",
    "itemType": "Trekker",
    "star": 4
  },
  {
    "name": "Sunny Breeze",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:21",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Lonely Dunes",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:21",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Brave the Wind",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:21",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Grand Feast",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:21",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Sunny Breeze",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:21",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Pink Dream",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:21",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Elysium",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:21",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "The Knight's Smith",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:21",
    "itemType": "Disc",
    "star": 4
  },
  {
    "name": "Auspicious Glow",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:21",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Ridge",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:21",
    "itemType": "Trekker",
    "star": 4
  },
  {
    "name": "Whoopla",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:21",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Fortitude",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:21",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Flare Frenzy",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:21",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Grand Feast",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:21",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Fortitude",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:21",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Homeward Path",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:21",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Crisp Morning",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:21",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Laru",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:21",
    "itemType": "Trekker",
    "star": 4
  },
  {
    "name": "Sunny Breeze",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:21",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Fortitude",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:21",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Starlit Hope",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:20",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Starlit Hope",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:20",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Homeward Path",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:20",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Sunny Breeze",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:20",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Homeward Path",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:20",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Pink Dream",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:20",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Whoopla",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:20",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Canace",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:20",
    "itemType": "Trekker",
    "star": 4
  },
  {
    "name": "Lonely Dunes",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:20",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Auspicious Glow",
    "banner": "Mirroring the Jade's Ideal",
    "time": "2026/01/13 18:20",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Sweet Creek",
    "banner": "Holy Night Gift Rush!",
    "time": "2025/12/30 02:05",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Flare Frenzy",
    "banner": "Holy Night Gift Rush!",
    "time": "2025/12/30 02:05",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Sunny Breeze",
    "banner": "Holy Night Gift Rush!",
    "time": "2025/12/28 08:46",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Elysium",
    "banner": "Holy Night Gift Rush!",
    "time": "2025/12/28 08:46",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Starlit Hope",
    "banner": "Holy Night Gift Rush!",
    "time": "2025/12/28 08:35",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Indigo Sunset",
    "banner": "Holy Night Gift Rush!",
    "time": "2025/12/28 08:35",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Elysium",
    "banner": "Holy Night Gift Rush!",
    "time": "2025/12/28 08:35",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Flora",
    "banner": "Holy Night Gift Rush!",
    "time": "2025/12/28 08:35",
    "itemType": "Trekker",
    "star": 4
  },
  {
    "name": "Grand Feast",
    "banner": "Holy Night Gift Rush!",
    "time": "2025/12/28 08:35",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Elysium",
    "banner": "Holy Night Gift Rush!",
    "time": "2025/12/28 08:35",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Homeward Path",
    "banner": "Holy Night Gift Rush!",
    "time": "2025/12/28 08:35",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Grand Feast",
    "banner": "Holy Night Gift Rush!",
    "time": "2025/12/28 08:35",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Sweet Creek",
    "banner": "Holy Night Gift Rush!",
    "time": "2025/12/28 08:35",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Starlit Hope",
    "banner": "Holy Night Gift Rush!",
    "time": "2025/12/28 08:35",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Leaf Her to Me",
    "banner": "Holy Night Gift Rush!",
    "time": "2025/12/28 08:28",
    "itemType": "Disc",
    "star": 4
  },
  {
    "name": "Indigo Sunset",
    "banner": "Holy Night Gift Rush!",
    "time": "2025/12/28 08:27",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Twin Moon Mischief",
    "banner": "Holy Night Gift Rush!",
    "time": "2025/12/27 04:01",
    "itemType": "Disc",
    "star": 4
  },
  {
    "name": "Tilia",
    "banner": "Holy Night Gift Rush!",
    "time": "2025/12/27 04:01",
    "itemType": "Trekker",
    "star": 4
  },
  {
    "name": "Delusion",
    "banner": "Holy Night Gift Rush!",
    "time": "2025/12/26 03:55",
    "itemType": "Disc",
    "star": 4
  },
  {
    "name": "Brave the Wind",
    "banner": "Holy Night Gift Rush!",
    "time": "2025/12/26 03:54",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Eclipse",
    "banner": "Holy Night Gift Rush!",
    "time": "2025/12/25 13:53",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Fortitude",
    "banner": "Holy Night Gift Rush!",
    "time": "2025/12/25 13:53",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Whoopla",
    "banner": "Holy Night Gift Rush!",
    "time": "2025/12/24 05:21",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Elysium",
    "banner": "Holy Night Gift Rush!",
    "time": "2025/12/24 05:21",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Sweet Creek",
    "banner": "Holy Night Gift Rush!",
    "time": "2025/12/24 05:21",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Pink Dream",
    "banner": "Holy Night Gift Rush!",
    "time": "2025/12/24 05:21",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Brave the Wind",
    "banner": "Holy Night Gift Rush!",
    "time": "2025/12/24 05:21",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Snowish Laru",
    "banner": "Holy Night Gift Rush!",
    "time": "2025/12/24 05:21",
    "itemType": "Trekker",
    "star": 5
  },
  {
    "name": "Eclipse",
    "banner": "Holy Night Gift Rush!",
    "time": "2025/12/24 05:21",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Bubbles",
    "banner": "Holy Night Gift Rush!",
    "time": "2025/12/24 05:21",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Crisp Morning",
    "banner": "Holy Night Gift Rush!",
    "time": "2025/12/24 05:21",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Iris",
    "banner": "Holy Night Gift Rush!",
    "time": "2025/12/24 05:21",
    "itemType": "Trekker",
    "star": 4
  },
  {
    "name": "Indigo Sunset",
    "banner": "A Fateful Encounter",
    "time": "2025/12/20 23:02",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Tilia",
    "banner": "A Fateful Encounter",
    "time": "2025/12/20 23:02",
    "itemType": "Trekker",
    "star": 4
  },
  {
    "name": "Sunny Breeze",
    "banner": "A Fateful Encounter",
    "time": "2025/12/20 23:02",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Flare Frenzy",
    "banner": "A Fateful Encounter",
    "time": "2025/12/20 23:02",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Eclipse",
    "banner": "A Fateful Encounter",
    "time": "2025/12/20 23:02",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Grand Feast",
    "banner": "A Fateful Encounter",
    "time": "2025/12/20 23:02",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Indigo Sunset",
    "banner": "A Fateful Encounter",
    "time": "2025/12/20 23:02",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Bubbles",
    "banner": "A Fateful Encounter",
    "time": "2025/12/20 23:02",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Starlit Hope",
    "banner": "A Fateful Encounter",
    "time": "2025/12/20 23:02",
    "itemType": "Disc",
    "star": 3
  },
  {
    "name": "Flare Frenzy",
    "banner": "A Fateful Encounter",
    "time": "2025/12/20 23:02",
    "itemType": "Disc",
    "star": 3
  },
    {
        "time": "2025/12/20 22:45",
        "name": "Pink Dream",
        "banner": "A Breezy Romance",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/12/20 22:45",
        "name": "Nazuka",
        "banner": "A Breezy Romance",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Trekker",
        "star": 5
      },
      {
        "time": "2025/12/20 22:45",
        "name": "Homeward Path",
        "banner": "A Breezy Romance",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/12/20 22:45",
        "name": "Eclipse",
        "banner": "A Breezy Romance",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/12/20 22:45",
        "name": "Starlit Hope",
        "banner": "A Breezy Romance",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/12/20 22:45",
        "name": "Whoopla",
        "banner": "A Breezy Romance",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/12/20 22:45",
        "name": "Bubbles",
        "banner": "A Breezy Romance",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/12/20 22:45",
        "name": "Sunny Breeze",
        "banner": "A Breezy Romance",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/12/20 22:45",
        "name": "Flare Frenzy",
        "banner": "A Breezy Romance",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/12/20 22:45",
        "name": "Fortitude",
        "banner": "A Breezy Romance",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/11/24 05:06",
        "name": "Eclipse",
        "banner": "The Promise of Melting Snow",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/11/24 05:06",
        "name": "Canace",
        "banner": "The Promise of Melting Snow",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Trekker",
        "star": 4
      },
      {
        "time": "2025/11/24 05:06",
        "name": "Crisp Morning",
        "banner": "The Promise of Melting Snow",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/11/24 05:06",
        "name": "Indigo Sunset",
        "banner": "The Promise of Melting Snow",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/11/24 05:06",
        "name": "Lonely Dunes",
        "banner": "The Promise of Melting Snow",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/11/24 05:06",
        "name": "Flare Frenzy",
        "banner": "The Promise of Melting Snow",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/11/24 05:06",
        "name": "Brave the Wind",
        "banner": "The Promise of Melting Snow",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/11/24 05:06",
        "name": "Grand Feast",
        "banner": "The Promise of Melting Snow",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/11/24 05:06",
        "name": "Homeward Path",
        "banner": "The Promise of Melting Snow",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/11/24 05:06",
        "name": "Grand Feast",
        "banner": "The Promise of Melting Snow",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/11/12 18:15",
        "name": "Starlit Hope",
        "banner": "Tide to the Full Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/11/12 18:15",
        "name": "Nazuna",
        "banner": "Tide to the Full Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Trekker",
        "star": 5
      },
      {
        "time": "2025/11/12 18:15",
        "name": "Auspicious Glow",
        "banner": "Tide to the Full Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/11/12 18:15",
        "name": "Sweet Creek",
        "banner": "Tide to the Full Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/11/12 18:15",
        "name": "Elysium",
        "banner": "Tide to the Full Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/11/12 18:15",
        "name": "Steam Syndrome",
        "banner": "Tide to the Full Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 4
      },
      {
        "time": "2025/11/12 18:15",
        "name": "Indigo Sunset",
        "banner": "Tide to the Full Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/11/12 18:15",
        "name": "The Shining",
        "banner": "Tide to the Full Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 4
      },
      {
        "time": "2025/11/12 18:15",
        "name": "Shia",
        "banner": "Tide to the Full Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Trekker",
        "star": 5
      },
      {
        "time": "2025/11/12 18:15",
        "name": "Starlit Hope",
        "banner": "Tide to the Full Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/11/12 18:14",
        "name": "Crisp Morning",
        "banner": "Tide to the Full Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/11/12 18:14",
        "name": "Pink Dream",
        "banner": "Tide to the Full Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/11/12 18:14",
        "name": "Sunny Breeze",
        "banner": "Tide to the Full Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/11/12 18:14",
        "name": "Kasimira",
        "banner": "Tide to the Full Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Trekker",
        "star": 4
      },
      {
        "time": "2025/11/12 18:14",
        "name": "Auspicious Glow",
        "banner": "Tide to the Full Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/11/12 18:14",
        "name": "Crisp Morning",
        "banner": "Tide to the Full Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/11/12 18:14",
        "name": "Lonely Dunes",
        "banner": "Tide to the Full Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/11/12 18:14",
        "name": "Shimiao",
        "banner": "Tide to the Full Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Trekker",
        "star": 4
      },
      {
        "time": "2025/11/12 18:14",
        "name": "Lonely Dunes",
        "banner": "Tide to the Full Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/11/12 18:14",
        "name": "Eclipse",
        "banner": "Tide to the Full Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/11/12 18:14",
        "name": "Whoopla",
        "banner": "Tide to the Full Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/11/12 18:14",
        "name": "Sweet Creek",
        "banner": "Tide to the Full Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/11/12 18:14",
        "name": "Sweet Creek",
        "banner": "Tide to the Full Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/11/12 18:14",
        "name": "Starlit Hope",
        "banner": "Tide to the Full Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/11/12 18:14",
        "name": "Grand Feast",
        "banner": "Tide to the Full Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/11/12 18:14",
        "name": "Starlit Hope",
        "banner": "Tide to the Full Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/11/12 18:14",
        "name": "Indigo Sunset",
        "banner": "Tide to the Full Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/11/12 18:14",
        "name": "Canace",
        "banner": "Tide to the Full Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Trekker",
        "star": 4
      },
      {
        "time": "2025/11/12 18:14",
        "name": "Flare Frenzy",
        "banner": "Tide to the Full Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/11/12 18:14",
        "name": "Brave the Wind",
        "banner": "Tide to the Full Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/11/12 14:05",
        "name": "Chixia",
        "banner": "Tide to the Full Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Trekker",
        "star": 5
      },
      {
        "time": "2025/11/12 14:04",
        "name": "Eclipse",
        "banner": "Tide to the Full Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/11/12 14:04",
        "name": "Fortitude",
        "banner": "Tide to the Full Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/11/12 14:04",
        "name": "Sweet Creek",
        "banner": "Tide to the Full Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/11/12 14:04",
        "name": "Kasimira",
        "banner": "Tide to the Full Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Trekker",
        "star": 4
      },
      {
        "time": "2025/11/12 14:04",
        "name": "Flare Frenzy",
        "banner": "Tide to the Full Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/11/12 14:04",
        "name": "Pink Dream",
        "banner": "Tide to the Full Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/11/12 14:03",
        "name": "Brave the Wind",
        "banner": "Tide to the Full Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/11/12 14:02",
        "name": "Elysium",
        "banner": "Tide to the Full Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/11/12 14:02",
        "name": "Indigo Sunset",
        "banner": "Tide to the Full Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/11/12 14:02",
        "name": "Brave the Wind",
        "banner": "Tide to the Full Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/11/12 14:02",
        "name": "Pink Dream",
        "banner": "Tide to the Full Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/11/12 14:02",
        "name": "Lonely Dunes",
        "banner": "Tide to the Full Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/11/12 14:02",
        "name": "Fortitude",
        "banner": "Tide to the Full Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/11/12 14:02",
        "name": "Tilia",
        "banner": "Tide to the Full Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Trekker",
        "star": 4
      },
      {
        "time": "2025/11/12 14:02",
        "name": "Starlit Hope",
        "banner": "Tide to the Full Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/11/12 14:02",
        "name": "Pink Dream",
        "banner": "Tide to the Full Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/11/12 14:02",
        "name": "Crisp Morning",
        "banner": "Tide to the Full Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/30 09:20",
        "name": "Sweet Creek",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/30 09:19",
        "name": "Lonely Dunes",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/30 09:08",
        "name": "Whoopla",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/30 09:08",
        "name": "Grand Feast",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/30 09:08",
        "name": "Jinglin",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Trekker",
        "star": 4
      },
      {
        "time": "2025/10/30 09:06",
        "name": "Starlit Hope",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 12:24",
        "name": "Auspicious Glow",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 12:24",
        "name": "Auspicious Glow",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 12:24",
        "name": "Fortitude",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:48",
        "name": "Lonely Dunes",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:48",
        "name": "Pink Dream",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:35",
        "name": "Auspicious Glow",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:35",
        "name": "Sunny Breeze",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:35",
        "name": "Brave the Wind",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:35",
        "name": "Teresa",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Trekker",
        "star": 4
      },
      {
        "time": "2025/10/29 11:35",
        "name": "Auspicious Glow",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:35",
        "name": "Flare Frenzy",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:35",
        "name": "Elysium",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:35",
        "name": "Fortitude",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:34",
        "name": "Starlit Hope",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:33",
        "name": "Eclipse",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:33",
        "name": "Fortitude",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:33",
        "name": "Sunny Breeze",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:33",
        "name": "Indigo Sunset",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:33",
        "name": "Jinglin",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Trekker",
        "star": 4
      },
      {
        "time": "2025/10/29 11:33",
        "name": "Fortitude",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:33",
        "name": "Auspicious Glow",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:33",
        "name": "Lonely Dunes",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:33",
        "name": "Crisp Morning",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:32",
        "name": "Flare Frenzy",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:32",
        "name": "Shimiao",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Trekker",
        "star": 4
      },
      {
        "time": "2025/10/29 11:32",
        "name": "Pink Dream",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:32",
        "name": "Auspicious Glow",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:32",
        "name": "Bubbles",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:32",
        "name": "Brave the Wind",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:32",
        "name": "Sunny Breeze",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:32",
        "name": "Bubbles",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:32",
        "name": "Auspicious Glow",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:32",
        "name": "Indigo Sunset",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:32",
        "name": "Pink Dream",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:32",
        "name": "Teresa",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Trekker",
        "star": 4
      },
      {
        "time": "2025/10/29 11:32",
        "name": "Sunny Breeze",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:32",
        "name": "Fortitude",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:32",
        "name": "Sunny Breeze",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:32",
        "name": "Eclipse",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:32",
        "name": "Whoopla",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:32",
        "name": "Starlit Hope",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:32",
        "name": "Homeward Path",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:32",
        "name": "Indigo Sunset",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:32",
        "name": "Brave the Wind",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:32",
        "name": "Shimiao",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Trekker",
        "star": 4
      },
      {
        "time": "2025/10/29 11:32",
        "name": "Indigo Sunset",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:32",
        "name": "Homeward Path",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:32",
        "name": "Unknown Fragrance",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 4
      },
      {
        "time": "2025/10/29 11:32",
        "name": "Pink Dream",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:32",
        "name": "Indigo Sunset",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:32",
        "name": "Indigo Sunset",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:32",
        "name": "Indigo Sunset",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:32",
        "name": "Sweet Creek",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:32",
        "name": "Sunny Breeze",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:32",
        "name": "Freesia",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Trekker",
        "star": 5
      },
      {
        "time": "2025/10/29 11:32",
        "name": "Starlit Hope",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:32",
        "name": "Fortitude",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:32",
        "name": "Whoopla",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:32",
        "name": "Whoopla",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:32",
        "name": "Bubbles",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:32",
        "name": "Lonely Dunes",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:32",
        "name": "Teresa",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Trekker",
        "star": 4
      },
      {
        "time": "2025/10/29 11:32",
        "name": "Sweet Creek",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:32",
        "name": "Auspicious Glow",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:31",
        "name": "Lonely Dunes",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:31",
        "name": "Eclipse",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:31",
        "name": "Flare Frenzy",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:31",
        "name": "Elysium",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:31",
        "name": "Eclipse",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:31",
        "name": "Canace",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Trekker",
        "star": 4
      },
      {
        "time": "2025/10/29 11:31",
        "name": "Auspicious Glow",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:31",
        "name": "Elysium",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:31",
        "name": "Elysium",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:31",
        "name": "Auspicious Glow",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:31",
        "name": "Auspicious Glow",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:31",
        "name": "Brave the Wind",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:31",
        "name": "Crisp Morning",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:31",
        "name": "Starlit Hope",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:31",
        "name": "Sweet Creek",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:31",
        "name": "Kasimira",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Trekker",
        "star": 4
      },
      {
        "time": "2025/10/29 11:31",
        "name": "Eclipse",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:31",
        "name": "Eclipse",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:31",
        "name": "Lonely Dunes",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/29 11:31",
        "name": "Indigo Sunset",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/24 07:10",
        "name": "Teresa",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Trekker",
        "star": 4
      },
      {
        "time": "2025/10/24 07:10",
        "name": "Crisp Morning",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/24 07:10",
        "name": "Grand Feast",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/24 07:10",
        "name": "Starlit Hope",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/24 07:10",
        "name": "Starlit Hope",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/24 07:10",
        "name": "Homeward Path",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/24 07:10",
        "name": "Sunny Breeze",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/24 07:10",
        "name": "Crisp Morning",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/24 07:10",
        "name": "Whoopla",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/24 07:10",
        "name": "Indigo Sunset",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/24 07:10",
        "name": "Jinglin",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Trekker",
        "star": 4
      },
      {
        "time": "2025/10/24 07:10",
        "name": "Brave the Wind",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/24 07:10",
        "name": "Flare Frenzy",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/24 07:10",
        "name": "Indigo Sunset",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/24 07:10",
        "name": "Crisp Morning",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/24 07:10",
        "name": "Auspicious Glow",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/24 07:10",
        "name": "Crisp Morning",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/24 07:10",
        "name": "Sunny Breeze",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/24 07:10",
        "name": "★Rolling Life★",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Unknown",
        "star": 4
      },
      {
        "time": "2025/10/24 07:10",
        "name": "Flare Frenzy",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/24 07:09",
        "name": "Caramel",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Trekker",
        "star": 4
      },
      {
        "time": "2025/10/24 07:09",
        "name": "Auspicious Glow",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/24 07:09",
        "name": "Indigo Sunset",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/24 07:09",
        "name": "Auspicious Glow",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/24 07:09",
        "name": "Grand Feast",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/24 07:09",
        "name": "The Shining",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 4
      },
      {
        "time": "2025/10/24 07:09",
        "name": "Sunny Breeze",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/24 07:09",
        "name": "Starlit Hope",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/24 07:09",
        "name": "Lonely Dunes",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      },
      {
        "time": "2025/10/24 07:09",
        "name": "Starlit Hope",
        "banner": "Blades Beneath the Moon",
        "bannerType": "Limited Trekker Banner",
        "itemType": "Disc",
        "star": 3
      }
]

@app.route("/")
def index():
    return render_template(
        "index.html",
        title="Place your title here"   # 👈 change title here
    )

@app.route("/api/pulls")
def pulls():
    return jsonify({"data": data})

if __name__ == "__main__":
    app.run(debug=True)
