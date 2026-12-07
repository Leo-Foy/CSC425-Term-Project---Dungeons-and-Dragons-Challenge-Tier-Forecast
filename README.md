# CSC425-Term-Project---Dungeons-and-Dragons-Challenge-Tier-Forecast

# Team Member information
- Leo Foy, individual contributor to the project

# Project Description
It is often hard to know how challenging a monster is in Dungeons and Dragons. The company behind Dungeons and Dragons has the ability to do rigorous testing of how statistics influence a monster’s general challenge. Dungeon Masters alone do not have this ability when making their own monsters. The Dungeon Masters guide, created by Dungeons and Dragons, even states that when modifying a creature or making your own, one shouldn’t change certain stats because it can alter the challenge rating, providing no further guidance on the matter. Thus, a model that can forecast a monster’s appropriate tier of play based upon the established trends found in existing monsters  is useful to a Dungeon Master.

# How does this work?
The model is a decision tree, which means it finds important features and asks a series of questions the drill down a "tree" of yes/no decisions. Hit points were found to be an important attribute, so for instance the model will look at the input hitpoints and ask if it is less than 100, if so the monster must be tier 1 or 2, then it asks for other attributes such as intelligence or dexterity until it has a final answer. 

# How do I run this?
- Have the latest version of python
- download this repository (All data for training is provided in this repository)
- grab dependencies: pandas, scikitlearn, and PyQt6
- in the console run: py frontend.py

Chatgpt helped create the frontend PyQt application, json was provided by Adam Kinney on github

