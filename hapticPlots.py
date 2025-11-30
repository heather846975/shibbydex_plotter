import os
import ast
import matplotlib
matplotlib.use('Qt5Agg')
import re
import matplotlib.pyplot as plt

#v path = "D:\deepconv-chess-master\Images\Domina\Rubber_Plugged_Ride\Rubber Plugged Ride.txt"

# with open(path) as f:
    # data = f.readlines()

def parse_string(testString):
    """
    Function to segragate data into key-value pairs from the loaded text file.

    Parameters
    ----------
    testString : str
        Test string from which key-value pairs msut be extracted.

    Returns
    -------
    key : str
        Key as stored in the original text.
    value : str
        Corresponding value, as stored in the original text.
    remText : str
        Remaining string after the key value pair has been removed.

    """
    if testString[0] == '{':
        testString = testString[1: -1]
    
    part = testString.partition(":")
    
    if part[2][0] == '{':
        value, remText = separateBraces(part[2])
    elif part[2][0] == '[':
        value, remText = separateBrackets(part[2])
    else:
        value, _, remText = part[2].partition(",")
    key = part[0].replace('"', "")

    return key, value, remText
    

def separateBraces(text):
    """
    Function to obtain data between a pair of braces {}.

    Parameters
    ----------
    text : str
        Input string.

    Returns
    -------
    text, text : str, str
        DESCRIPTION.
    TYPE
        DESCRIPTION.

    """
    openNum, closeNum = 0, 0
    for i in range(len(text)):
        if text[i] == '{':
            openNum += 1
        elif text[i] =='}':
            closeNum += 1
        elif openNum == closeNum:
            if i < len(text):
                return text[0: i], text[i+1:]
            else:
                return text[0: i], None
        
def separateBrackets(text):
    """
    

    Parameters
    ----------
    text : TYPE
        DESCRIPTION.

    Returns
    -------
    TYPE
        DESCRIPTION.
    TYPE
        DESCRIPTION.

    """
    openNum, closeNum = 0, 0
    for i in range(len(text)):
        if text[i] == '[':
            openNum += 1
        elif text[i] ==']':
            closeNum += 1
        elif openNum == closeNum:
            if i < len(text):
                return text[0: i], text[i+1:]
            else:
                return text[0: i], None
    


def main(path=None):
    """
    

                                                 
    ----------
    path : TYPE, optional
        DESCRIPTION. The default is None.

    Returns
    -------
    list
        DESCRIPTION.

    """

    if not path:
        path = 'D:\Images\Domina\Rubber_Plugged_Ride\Rubber Plugged Ride.txt'
    
    name = os.path.splitext(os.path.split(path)[1])[0]

    with open(path) as f:
        print(path)
        data = f.readlines()

    key, value, remText = parse_string(data[0])
    dataDict = {}
    dataDict[key] = value
    if key == 'actions':
        remText = None

    while remText:
        key, value, remText = parse_string(remText)
        
        if '[' in value:
            value = ast.literal_eval(value)
        elif '{' in value:
            value = ast.literal_eval(value)
        dataDict[key] = value

    times = [i.get('at') for i in dataDict.get('actions') if isinstance(i, dict)]
    positions = [i.get('pos') for i in dataDict.get('actions') if isinstance(i, dict)]
    times = dataDict.get('actions') if isinstance(dataDict.get('actions'), str) else times

    if isinstance(times, str):
        times = times[1:-1]
        #print(times)
        dictStrings = times.split(",")
        dictStrings = [re.sub("{", "", d) for d in dictStrings]
        dictStrings = [re.sub("}", "", d) for d in dictStrings]
        times, positions = dictStrings[::2], dictStrings[1::2]
        times, positions = [int(t.split(":")[1]) for t in times], [int(p.split(":")[1]) for p in positions]

    times.insert(0, 0)
    positions.insert(0, 0)

    times = [t/60000 for t in times]

    if __name__ == '__main__':
        plt.step(times, positions, label=name)
        plt.xlabel('Time (min)')
        plt.ylabel('Vibration level (%)')
        plt.legend()
        plt.show()
    else:
        return [times, positions, name]


if __name__ == '__main__':
    main()