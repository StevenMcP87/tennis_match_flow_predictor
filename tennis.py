import matplotlib.pyplot as plt
import random

# The index of each name corresponds the the index of the statistics representing that player in stats
names = ["Alexander Zverev", "Francisco Cerundolo", "Jakub Mensik", "Alexander Bublik", "Taylor Fritz", "Casper Ruud", "Daniil Medvedev", "Brandon Nakashima", "Jack Draper", "Tommy Paul", "Frances Tiafoe", "Matteo Arnaldi", "Alex de Minaur", "Lorenzo Musetti", "Grigor Dimitrov", "Gabriel Diallo"]

# Each player has a list of 5 lists representing their stats
# Each player's list holds data in this order:
# [percentage of first serves in, percentage of points won on first serve, percentage of points won on second serve, percentage of points won returning first serves, percentage of points won returning second serves]
# Each innermost list holds the data for these values across surfaces in this order:
# [hard court percentages, clay court percentages, grass court percentages]
# Note that there are a lot of 0s in the data
# The model didn't need to simulate matches between most of the players off clay, so only the clay (middle) element is filled for all of the players
stats = [
    [[0.685, 0.700, 0.722], [0.775, 0.747, 0.842], [0.557, 0.518, 0.582], [0.299, 0.325, 0.252], [0.532, 0.534, 0.459]],
    [[0.596, 0.642, 0.604], [0.701, 0.695, 0.712], [0.521, 0.548, 0.512], [0.291, 0.361, 0.201], [0.534, 0.517, 0.357]],
    [[0.602, 0.585, 0.568], [0.783, 0.757, 0.748], [0.465, 0.465, 0.459], [0.291, 0.326, 0.248], [0.499, 0.489, 0.517]],
    [[0.000, 0.598, 0.631], [0.000, 0.692, 0.825], [0.000, 0.487, 0.460], [0.000, 0.281, 0.250], [0.000, 0.473, 0.496]],
    [[0.638, 0.607, 0.655], [0.784, 0.755, 0.843], [0.550, 0.491, 0.617], [0.264, 0.315, 0.247], [0.517, 0.470, 0.490]],
    [[0.674, 0.643, 0.616], [0.721, 0.698, 0.776], [0.525, 0.532, 0.551], [0.272, 0.319, 0.313], [0.493, 0.535, 0.474]],
    [[0.000, 0.587, 0.000], [0.000, 0.701, 0.000], [0.000, 0.431, 0.000], [0.000, 0.383, 0.000], [0.000, 0.501, 0.000]],
    [[0.000, 0.661, 0.000], [0.000, 0.723, 0.000], [0.000, 0.530, 0.000], [0.000, 0.281, 0.000], [0.000, 0.491, 0.000]],
    [[0.607, 0.574, 0.623], [0.762, 0.752, 0.839], [0.525, 0.539, 0.513], [0.313, 0.303, 0.273], [0.513, 0.540, 0.504]],
    [[0.000, 0.605, 0.000], [0.000, 0.682, 0.000], [0.000, 0.556, 0.000], [0.000, 0.368, 0.000], [0.000, 0.533, 0.000]],
    [[0.000, 0.552, 0.000], [0.000, 0.725, 0.000], [0.000, 0.515, 0.000], [0.000, 0.295, 0.000], [0.000, 0.528, 0.000]],
    [[0.000, 0.552, 0.000], [0.000, 0.679, 0.000], [0.000, 0.502, 0.000], [0.000, 0.318, 0.000], [0.000, 0.504, 0.000]],
    [[0.000, 0.551, 0.000], [0.000, 0.717, 0.000], [0.000, 0.562, 0.000], [0.000, 0.369, 0.000], [0.000, 0.545, 0.000]],
    [[0.000, 0.682, 0.000], [0.000, 0.688, 0.000], [0.000, 0.544, 0.000], [0.000, 0.328, 0.000], [0.000, 0.559, 0.000]],
    [[0.000, 0.575, 0.000], [0.000, 0.758, 0.000], [0.000, 0.527, 0.000], [0.000, 0.315, 0.000], [0.000, 0.496, 0.000]],
    [[0.000, 0.773, 0.000], [0.000, 0.773, 0.000], [0.000, 0.636, 0.000], [0.000, 0.109, 0.000], [0.000, 0.436, 0.000]],
]

# This list contains boolean values representing which player won which point in the 2025 men's Madrid Open final
# Each game is given its own line, there are additional lines between sets
# This is used to make matchflow comparisons
actualflow = [True, True, True, False, False, True,
              False, True, False, False, False,
              True, False, True, False, False, False,
              True, False, True, False, False, False,
              False, True, True, False, True, True,
              True, True, False, False, False, False,
              True, False, True, True, True,
              True, False, False, False, True, False,
              False, True, True, False, True, True,
              True, False, False, True, True, True,
              True, False, True, True, True,
              True, False, False, True, True, True,
              
              True, False, True, True, True,
              False, False, False, False,
              True, False, False, True, True, False, True, False, True, True,
              False, False, False, True, False,
              True, False, True, True, False, True,
              False, False, False, False,
              False, False, True, False, False,
              False, True, True, True, False, False, False, False,
              False, False, False, True, True, False,
              
              False, True, True, False, False, True, False, False,
              True, False, True, True, True,
              True, False, True, False, True, False, False, True, False, True, False, True, True, False, True, False, False, False,
              True, False, False, True, False, True, False, True, True, True,
              False, False, True, True, True, False, True, True,
              False, True, True, True, True,
              True, False, False, True, True, False, False, False,
              True, True, False, False, True, True,
              False, False, False, False,
              True, True, True, True]

# Used to run through the flow of the actual match to generate matchflow
actualflowindex = 0

# Calculates each player's win probability on each serve
def probs(player1, player2, surface):
    # Average player's serve and return win percentages
    firsts = [0.75, 0.69, 0.75]
    seconds = [0.57, 0.55, 0.54]
    firstr = [0.25, 0.31, 0.25]
    secondr = [0.43, 0.45, 0.46]
    
    # Computations of win percentages using the equations discussed in the paper
    fp1 = player1[1][surface]*firstr[surface]/player2[3][surface]
    sp1 = player1[2][surface]*secondr[surface]/player2[4][surface]
    fp2 = player2[1][surface]*firstr[surface]/player1[3][surface]
    sp2 = player2[2][surface]*secondr[surface]/player1[4][surface]

    # Probabilities are returned
    return [fp1, sp1, fp2, sp2]

# Returns the next point from the actual match's result
def actualpoint(player1, player2, surface, percentages, server):
    global actualflowindex
    result = actualflow[actualflowindex]
    actualflowindex += 1
    return result

# Simulates an actual point using the calculated percentages and the players' first serve stats
def point(player1, player2, surface, percentages, server):
    # If player 1 is the server, use their stats
    if(server):
        # Roll to check if the player gets their first serve in
        firstserve = random.random() < player1[surface]
        # If so, use first serve numbers
        if(firstserve):
            return random.random() < percentages[0]
        # Otherwise, use second serve numbers
        else:
            return random.random() < percentages[1]
    # Otherwise use player 2's stats
    else:
        # Roll to check if the player gets their first serve in
        firstserve = random.random() < player2[surface]
        # If so, use first serve numbers
        if(firstserve):
            return random.random() > percentages[2]
        # Otherwise, use second serve numbers
        else:
            return random.random() > percentages[3]

# Games are played as a sequence of points
def game(player1, player2, surface, percentages, server):
    # Total points by each player
    p1points = 0
    p2points = 0
    # flow is the amount of advantage player 1 has in each game on the given point
    # Negative flow means that player 2 has the advantage
    flow = []
    # floww is the list of which player won which point of the game
    floww = []
    # Loop until the game ends, forcing a return
    while True:
        # Run a point
        if(point(player1, player2, surface, percentages, server)):
            p1points += 1
            floww.append(True)
        else:
            p2points += 1
            floww.append(False)
        
        # Calculate next flow value
        p1win = max(4-p1points,p2points+2-p1points)
        p2win = max(4-p2points,p1points+2-p2points)
        flow.append(float(p2win-p1win)/float(max(p1win,p2win)))
        
        # Return if a player has won
        if(p1points >= 4 and p1points >= p2points + 2):
            return (True, flow, floww)
        if(p2points >= 4 and p2points >= p1points + 2):
            return (False, flow, floww)

# Tiebreaks are a special kind of game played when a set reaches 6-6
def tiebreak(player1, player2, surface, percentages, server):  
    # Used to track if a player has played a point on serve yet
    # Starts as true because the server switches after the first point
    pointplayed = True
    # Total points by each player
    p1points = 0
    p2points = 0
    # flow is the amount of advantage player 1 has in each game on the given point
    # Negative flow means that player 2 has the advantage
    flow = []
    # floww is the list of which player won which point of the game
    floww = []
    # Loop until the game ends, forcing a return
    while True:
        if(point(player1, player2, surface, percentages, server)):
            p1points += 1
            floww.append(True)
        else:
            p2points += 1
            floww.append(False)

        # Calculate next flow value
        p1win = max(7-p1points,p2points+2-p1points)
        p2win = max(7-p2points,p1points+2-p2points)
        flow.append(float(p2win-p1win)/float(max(p1win,p2win)))

        # Return if a player has won
        if(p1points >= 7 and p1points >= p2points + 2):
            return (True, flow, floww)
        if(p2points >= 7 and p2points >= p1points + 2):
            return (False, flow, floww)
        
        # Flip the server if the current server has already played a service point
        if(pointplayed == True):
            server = not server
        
        # Flip this regardless
        pointplayed = not pointplayed

# Sets are a sequence of games
def set(player1, player2, surface, percentages, server):
    # Sets up variables
    games = [0, 0]
    serve = server == 0
    setflow = []
    setfloww = []
    # gameends holds the indexes of the last point in each game across all points in the set
    gameends = []
    
    # Loop while no one has won
    while((games[0] < 6 and games[1] < 6) or (games[0] == 6 and games[1] == 6) or (games[0]+games[1] == 11)):
        
        # Collect game data
        winner = False
        flow = []
        floww = []
        if(not (games[0] == 6 and games[1] == 6)):
            winner, flow, floww = game(player1, player2, surface, percentages, serve)
        else:
            winner, flow, floww = tiebreak(player1, player2, surface, percentages, serve)
        
        # Compute flow
        p1win = 0
        p2win = 0
        if(games[0] < 5 and games[1] < 5):
            p1win = 6 - games[0]
            p2win = 6 - games[1]
        elif(games[0] == 5 and games[1] < 5):
            p1win = 6 - games[0]
            p2win = 7 - games[1]
        elif(games[0] < 5 and games[1] == 5):
            p1win = 7 - games[0]
            p2win = 6 - games[1]
        else:
            p1win = 7 - games[0]
            p2win = 7 - games[1]
        for point in flow:
            setflow.append((float(p2win-p1win)+point)/float(max(p1win,p2win)))
        for win in floww:
            setfloww.append(win)
        gameends.append(len(setflow)-1)
        
        # Add a game the winner
        if(winner):
            games[0] += 1
        else:
            games[1] += 1

        # Flip server
        serve = not serve
    # Return set results
    return (games, setflow, gameends, setfloww)

# Matches are a sequence of sets
def match(player1, player2, surface):
    # Set up variables
    percentages = probs(player1, player2, surface)
    scores = []
    matchflow = []
    matchfloww = []
    gameends = []
    # setends holds the indexes of the last point in each set across all points in the match
    setends = []
    # Pick a server randomly
    server = random.randint(0, 1)
    # Run the first set, add its results to the data
    set1, set1flow, gameends1, set1floww = set(player1[0], player2[0], surface, percentages, server)
    scores.append(set1)
    for point in gameends1:
        gameends.append(point)
    for point in set1flow:
        matchflow.append(point/2.0)
    for win in set1floww:
        matchfloww.append(win)
    setends.append(len(matchflow)-1)
    # Compute the next server
    server += scores[0][0] + scores[0][1]
    server %= 2
    # Run the second set, add its results to the data
    set2, set2flow, gameends2, set2floww = set(player1[0], player2[0], surface, percentages, server)
    scores.append(set2)
    for point in gameends2:
        gameends.append(point+len(matchflow))
    for point in set2flow:
        if(scores[0][0] > scores[0][1]):
            matchflow.append(0.5+point/2.0)
        else:
            matchflow.append(-0.5+point/2.0)
    for win in set2floww:
        matchfloww.append(win)
    setends.append(len(matchflow)-1)
    # If either player has won, return the match result
    if(scores[0][0] > scores[0][1] and scores[1][0] > scores[1][1]):
        return (scores, matchflow, matchfloww, gameends, setends)
    if(scores[0][0] < scores[0][1] and scores[1][0] < scores[1][1]):
        return (scores, matchflow, matchfloww, gameends, setends)
    # Otherwise, continue, and compute the next server
    server += scores[1][0] + scores[1][1]
    server %= 2
    # Run the third set, add its results to the data
    set3, set3flow, gameends3, set3floww = set(player1[0], player2[0], surface, percentages, server)
    scores.append(set3)
    for point in gameends3:
        gameends.append(point+len(matchflow))
    for point in set3flow:
        matchflow.append(point)
    for win in set3floww:
        matchfloww.append(win)
    setends.append(len(matchflow)-1)
    # Return the final results
    return (scores, matchflow, matchfloww, gameends, setends)
    
# Remaining functions are used to display results

# Given a match's results, print out the results to console
def printresults(score, name1, name2):
    if(score[-1][0] > score[-1][1]):
        scorestring = f"{score[0][0]}-{score[0][1]} {score[1][0]}-{score[1][1]}"
        if(len(score) == 3):
            scorestring += f" {score[2][0]}-{score[2][1]}"
        print(f"{name1} def. {name2}, {scorestring}")
        return True
    else:
        scorestring = f"{score[0][1]}-{score[0][0]} {score[1][1]}-{score[1][0]}"
        if(len(score) == 3):
            scorestring += f" {score[2][1]}-{score[2][0]}"
        print(f"{name2} def. {name1}, {scorestring}")
        return False

# Given a match's results, graph the matchflow
def graphflow(score, name1, name2, matchflow, matchfloww, gameends, setends):
    p1points = []
    p2points = []
    p1games = []
    p2games = []
    p1sets = []
    p2sets = []
    p1pointsind = []
    p2pointsind = []
    p1gamesind = []
    p2gamesind = []
    p1setsind = []
    p2setsind = []

    for i in range(len(matchflow)):
        if matchfloww[i]:
            p1pointsind.append(i)
            p1points.append(matchflow[i])
        else:
            p2pointsind.append(i)
            p2points.append(matchflow[i])
    
    for i in gameends:
        if matchfloww[i]:
            p1gamesind.append(i)
            p1games.append(matchflow[i])
        else:
            p2gamesind.append(i)
            p2games.append(matchflow[i])
    
    for i in setends:
        if matchfloww[i]:
            p1setsind.append(i)
            p1sets.append(matchflow[i])
        else:
            p2setsind.append(i)
            p2sets.append(matchflow[i])

    plt.figure()
    title = ""
    if(score[-1][0] > score[-1][1]):
        scorestring = f"{score[0][0]}-{score[0][1]} {score[1][0]}-{score[1][1]}"
        if(len(score) == 3):
            scorestring += f" {score[2][0]}-{score[2][1]}"
        title = f"{name1} def. {name2}, {scorestring} (Simulated)"
    else:
        scorestring = f"{score[0][1]}-{score[0][0]} {score[1][1]}-{score[1][0]}"
        if(len(score) == 3):
            scorestring += f" {score[2][1]}-{score[2][0]}"
        title = f"{name2} def. {name1}, {scorestring} (Simulated)"
    plt.title(title)
    p0, = plt.plot(matchflow, c='blue')
    p1 = plt.scatter(p1pointsind, p1points, s=10, c='red')
    p2 = plt.scatter(p1gamesind, p1games, s=25, c='red')
    p3 = plt.scatter(p1setsind, p1sets, s=50, c='red')
    p4 = plt.scatter(p2pointsind, p2points, s=10, c='green')
    p5 = plt.scatter(p2gamesind, p2games, s=25, c='green')
    p6 = plt.scatter(p2setsind, p2sets, s=50, c='green')
    plt.legend([p0, p1, p2, p3, p4, p5, p6], ["Matchflow", f"{name1} Points", f"{name1} Games", f"{name1} Sets", f"{name2} Points", f"{name2} Games", f"{name2} Sets"],framealpha=0.5)
    plt.xlabel('Points Played')
    plt.ylabel('Advantage')
    plt.show()

# Simulate a given amount of matches between 2 players
def h2h(stats, names, player1index, player2index, surface, amt):
    p1wins = 0.0
    p2wins = 0.0
    for i in range(amt):
        scores, _, _, _, _ = match(stats[player1index], stats[player2index], surface)
        if(scores[-1][0] > scores[-1][1]):
            p1wins += 100.0/float(amt)
        else:
            p2wins += 100.0/float(amt)

    print(f"{names[player1index]} wins {p1wins:.2f}% of the time and { names[player2index]} wins {p2wins:.2f}% of the time")

# Run an entire tournament
def runtournament(stats, names, surface):
    stats2 = stats
    names2 = names
    while len(stats2) > 1:
        stats3 = []
        names3 = []
        for i in range(0, len(stats2), 2):
            scores, _, _, _, _ = match(stats2[i], stats2[i+1], surface)
            if printresults(scores, names2[i], names2[i+1]):
                stats3.append(stats2[i])
                names3.append(names2[i])
            else:
                stats3.append(stats2[i+1])
                names3.append(names2[i+1])
        stats2 = stats3
        names2 = names3
    return names2[0]

# Run a given number of tournaments
def runtournamentmany(stats, names, surface, amt):
    totwins = [0.0] * len(stats)
    for i in range(amt):
        totwins[names.index(runtournament(stats, names, surface))] += 100.0/float(amt)
    for i in range(len(stats)):
        print(f"{names[i]} wins the tournament {totwins[i]:.2f}% of the time")

# Runs a match and graphs the flow of the match
def runmatchandgraphflow(stats, names, player1, player2, surface):
    scores, matchflow, matchfloww, gameends, setends = match(stats[player1], stats[player2], surface)
    printresults(scores, names[player1], names[player2])
    graphflow(scores, names[player1], names[player2], matchflow, matchfloww, gameends, setends)