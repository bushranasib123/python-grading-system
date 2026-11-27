while True:
    print ('Enter Your Marks!')
    marks = int (input ('>'))
    if marks >= 80:
        print (' Congratulations! You got an A grade! ')
    elif marks >= 70:
        print ('Perfect you got a B grade!')
    elif marks >= 60:
        print ('Good you got a C grade!')
    elif marks >= 50:
        print ('You got a D grade!')
    elif marks >= 1:   
        print ('Sorry you failed.')    
    else:
        print ('Invalid input, please enter a number between 1 and 100.')  
        break