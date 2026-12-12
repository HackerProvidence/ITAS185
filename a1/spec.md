
<!-- AI disclosure: ChatGPT helped create the test plan. -->

# Project Vegas — Specification

## Project Description

Project Vegas is a Fallout: New Vegas weapon records application.
It allows users to manage, sort, filter and compare weapons.
Weapon information is saved in a CSV file between sessions.

## IPO Table

| Action | Input | Processing | Output |
|---|---|---|---|
| Add | Name, damage, value, type | Validate information and create a weapon | Weapon added |
| Update | Weapon name and new information | Find and update the weapon | Weapon updated |
| Remove | Weapon name and confirmation | Find and remove the weapon if confirmed | Weapon removed or removal cancelled |
| Search | Weapon name | Find the matching weapon | Weapon information or not found |
| Display all | Sorting choice | Sort weapons by selected field | Aligned weapon table |
| Filter | Minimum damage | Find weapons meeting minimum damage | Filtered weapon table |
| Compare | Two weapon names | Compare damage and damage per cap | Comparison results |
| Exit | Menu choice 8 | Save records and close application | Exit message |

## Test Plan

| Test | Action | Input | Expected Result |
|---|---|---|---|
| 1 | Add | Test Rifle, 25, 500, Rifle | Weapon added |
| 2 | Update | Test Rifle, 35, 600, Rifle | Weapon updated |
| 3 | Search | Test Rifle | Updated weapon displayed |
| 4 | Search | Unknown Weapon | Weapon not found |
| 5 | Update | Unknown Weapon | Weapon not found |
| 6 | Remove | Test Rifle, n | Removal cancelled |
| 7 | Remove | Test Rifle, Y | Weapon removed |
| 8 | Invalid menu | 99 | Invalid choice message |
| 9 | Invalid menu | hello | Invalid choice message |
| 10 | Add | Bad Rifle, -10, 500 | Negative value rejected |
| 11 | Sort | Display all, sort by damage | Weapons sorted by damage |
| 12 | Filter | Minimum damage 20 | Only weapons with damage of 20 or more |
| 13 | Compare | That Gun, Service Rifle | Highest damage and best value displayed |
| 14 | File persistence | Exit and restart | Saved weapons remain |
| 15 | Missing CSV | Temporarily rename records.csv and restart | Application starts empty |
| 16 | Empty list display | Choice 5 | No weapons available |
| 17 | Empty list search | Choice 4, Test Rifle | Weapon not found |
| 18 | Empty list update | Choice 2, Test Rifle | Weapon not found |
| 19 | Empty list remove | Choice 3, Test Rifle | Weapon not found |
| 20 | Empty list filter | Choice 6 | No weapons available |
| 21 | Empty list compare | Choice 7 | At least two weapons required |
| 22 | Empty list exit | Choice 8 | Application saves and exits |
| 23 | Empty list add | Test Rifle, 25, 500, Rifle | First weapon added successfully |
| 24 | Zero value comparison | Compare two weapons, one worth zero caps | Warning instead of division by zero |
