import xml.etree.ElementTree as ET

def flatten_and_join(solfa_list):
    return ''.join([item for sublist in solfa_list for item in sublist])

def transcribe_to_solfa(file_path):
    tree = ET.parse(file_path)
    print("File parsed successfully")
    root = tree.getroot()
    print("Root element:", root.tag)
    key_signature = root.find('.//key')
    fifths = int(key_signature.find('fifths').text)
    print_measures = root.findall('.//measure[print]')
    print("Number of measures with a <print> tag:", len(print_measures))

    solfa = []
    treble = []
    bass = []
    soprano_solfa = []
    alto_solfa = []
    tenor_solfa = []
    bass_solfa = []

    for measure in print_measures:
        clefs = measure.findall('.//clef')
        for clef in clefs:
            sign = clef.find('.//sign')
            if sign is not None:
                print("The various clef signs are:", sign.text)
                if sign.text == 'G':
                    sub_measure = measure.findall('.//measure')
                    print("Number of measures under measure with <print> tag measure is", len(sub_measure))
                    for measure in sub_measure:
                        notes = measure.findall('.//note')
                        #print("Number of notes are:", len(notes))
                        for note in notes:
                            pitch = note.find('pitch')
                            if pitch is not None:
                                step = pitch.find('step').text
                                if fifths == 0:  #1 C major
                                    if step == 'C':
                                        treble.append(' do')
                                    elif step == 'D': 
                                        treble.append(' re')
                                    elif step == 'E': 
                                        treble.append(' mi')
                                    elif step == 'F': 
                                        treble.append(' fa')
                                    elif step == 'G': 
                                        treble.append(' so')
                                    elif step == 'A': 
                                        treble.append(' la')
                                    else:  
                                        treble.append(' ti')
                                elif fifths == 2:#2 D major 
                                    if step == 'D': 
                                        treble.append(' do')
                                    elif step == 'E': 
                                        treble.append(' re')
                                    elif step == 'F': 
                                        treble.append(' mi')
                                    elif step == 'G': 
                                        treble.append(' fa')
                                    elif step == 'A': 
                                        treble.append(' so')
                                    elif step == 'B': 
                                        treble.append(' la')
                                    else:  
                                        treble.append(' ti')
                                elif fifths == 4:#3 E major 
                                    if step == 'E': 
                                        treble.append(' do')
                                    elif step == 'F': 
                                        treble.append(' re')
                                    elif step == 'G': 
                                        treble.append(' mi')
                                    elif step == 'A': 
                                        treble.append(' fa')
                                    elif step == 'B': 
                                        treble.append(' so')
                                    elif step == 'C': 
                                        treble.append(' la')
                                    else:  
                                        treble.append(' ti')
                                elif fifths == 6:#4 F major
                                    if step == 'F': 
                                        treble.append(' do')
                                    elif step == 'G': 
                                        treble.append(' re')
                                    elif step == 'A': 
                                        treble.append(' mi')
                                    elif step == 'B': 
                                        treble.append(' fa')
                                    elif step == 'C': 
                                        treble.append(' so')
                                    elif step == 'D': 
                                        treble.append(' la')
                                    else:  
                                        treble.append(' ti')
                                elif fifths == 1:#5 G major 
                                    if step == 'G': 
                                        treble.append(' do')
                                    elif step == 'A': 
                                        treble.append(' re')
                                    elif step == 'B': 
                                        treble.append(' mi')
                                    elif step == 'C': 
                                        treble.append(' fa')
                                    elif step == 'D': 
                                        treble.append(' so')
                                    elif step == 'E': 
                                        treble.append(' la')
                                    else:  
                                        treble.append(' ti')
                                elif fifths == 3:#6 A major
                                    if step == 'A': 
                                        treble.append(' do')
                                    elif step == 'B': 
                                        treble.append(' re')
                                    elif step == 'C': 
                                        treble.append(' mi')
                                    elif step == 'D': 
                                        treble.append(' fa')
                                    elif step == 'E': 
                                        treble.append(' so')
                                    elif step == 'F': 
                                        treble.append(' la')
                                    else:  
                                        treble.append(' ti')
                                elif fifths == 5:#7 B major
                                    if step == 'B': 
                                        treble.append(' do')
                                    elif step == 'C': 
                                        treble.append(' re')
                                    elif step == 'D': 
                                        treble.append(' mi')
                                    elif step == 'E': 
                                        treble.append(' fa')
                                    elif step == 'F': 
                                        treble.append(' so')
                                    elif step == 'G': 
                                        treble.append(' la')
                                    else:  
                                        treble.append(' ti')
                                elif fifths == 7:#8  Cb major
                                    if step == 'C': 
                                        treble.append(' do')
                                    elif step == 'D': 
                                        treble.append(' re')
                                    elif step == 'E': 
                                        treble.append(' mi')
                                    elif step == 'F': 
                                        treble.append(' fa')
                                    elif step == 'G': 
                                        treble.append(' so')
                                    elif step == 'A': 
                                        treble.append(' la')
                                    else:  
                                        treble.append(' ti')
                                elif fifths == -1:  #9 Fb major
                                    if step == 'F': 
                                        treble.append(' do')
                                    elif step == 'G': 
                                        treble.append(' re')
                                    elif step == 'A': 
                                        treble.append(' mi')
                                    elif step == 'B': 
                                        treble.append(' fa')
                                    elif step == 'C': 
                                        treble.append(' so')
                                    elif step == 'D': 
                                        treble.append(' la')
                                    else:  
                                        treble.append(' ti')        
                                elif fifths == -2:#10 Bb major
                                    if step == 'B': 
                                        treble.append(' do')
                                    elif step == 'C': 
                                        treble.append(' re')
                                    elif step == 'D': 
                                        treble.append(' mi')
                                    elif step == 'E': 
                                        treble.append(' fa')
                                    elif step == 'F': 
                                        treble.append(' so')
                                    elif step == 'G': 
                                        treble.append(' la')
                                    else:  
                                        treble.append(' ti')
                                elif fifths == -3:#11 Eb major 
                                    if step == 'E': 
                                        treble.append(' do')
                                    elif step == 'F': 
                                        treble.append(' re')
                                    elif step == 'G': 
                                        treble.append(' mi')
                                    elif step == 'A': 
                                        treble.append(' fa')
                                    elif step == 'B': 
                                        treble.append(' so')
                                    elif step == 'C': 
                                        treble.append(' la')
                                    else:  
                                        treble.append(' ti')
                                elif fifths == -4:#12 Ab major 
                                    if step == 'A': 
                                        treble.append(' do')
                                    elif step == 'B': 
                                        treble.append(' re')
                                    elif step == 'C': 
                                        treble.append(' mi')
                                    elif step == 'D': 
                                        treble.append(' fa')
                                    elif step == 'E': 
                                        treble.append(' so')
                                    elif step == 'F': 
                                        treble.append(' la')
                                    else:  
                                        treble.append(' ti')
                                elif fifths == -5:#13 Db major 
                                    if step == 'D': 
                                        treble.append(' do')
                                    elif step == 'E': 
                                        treble.append(' re')
                                    elif step == 'F': 
                                        treble.append(' mi')
                                    elif step == 'G': 
                                        treble.append(' fa')
                                    elif step == 'A': 
                                        treble.append(' so')
                                    elif step == 'B': 
                                        treble.append(' la')
                                    else:  
                                        treble.append(' ti')
                                elif fifths == -6:#14 Gb major
                                    if step == 'G': 
                                        treble.append(' do')
                                    elif step == 'A': 
                                        treble.append(' re')
                                    elif step == 'B': 
                                        treble.append(' mi')
                                    elif step == 'C': 
                                        treble.append(' fa')
                                    elif step == 'D': 
                                        treble.append(' so')
                                    elif step == 'E': 
                                        treble.append(' la')
                                    else:  
                                        treble.append(' ti')
                                else:  #15 Cb major 
                                    if step == 'C': 
                                        treble.append(' do')
                                    elif step == 'D': 
                                        treble.append(' re')
                                    elif step == 'E': 
                                        treble.append(' mi')
                                    elif step == 'F': 
                                        treble.append(' fa')
                                    elif step == 'G': 
                                        treble.append(' so')
                                    elif step == 'A': 
                                        treble.append(' la')
                                    else:  
                                        treble.append(' ti')
                                    
                else:# sign == 'F':
                    sub_measure = measure.findall('.//measure')
                    #print("Number of notes are:", len(notes))
                    for measure in sub_measure:
                        notes = measure.findall('.//note')
                        for note in notes:
                            pitch = note.find('pitch')
                            if pitch is not None:
                                step = pitch.find('step').text
                                if fifths == 0:  #1 C major
                                    if step == 'C':
                                        bass.append(' do')
                                    elif step == 'D': 
                                        bass.append(' re')
                                    elif step == 'E': 
                                        bass.append(' mi')
                                    elif step == 'F': 
                                        bass.append(' fa')
                                    elif step == 'G': 
                                        bass.append(' so')
                                    elif step == 'A': 
                                        bass.append(' la')
                                    else:  
                                        bass.append(' ti')
                                elif fifths == 2:#2 D major 
                                    if step == 'D': 
                                        bass.append(' do')
                                    elif step == 'E': 
                                        bass.append(' re')
                                    elif step == 'F': 
                                        bass.append(' mi')
                                    elif step == 'G': 
                                        bass.append(' fa')
                                    elif step == 'A': 
                                        bass.append(' so')
                                    elif step == 'B': 
                                        bass.append(' la')
                                    else:  
                                        bass.append(' ti')
                                elif fifths == 4:#3 E major 
                                    if step == 'E': 
                                        bass.append(' do')
                                    elif step == 'F': 
                                        bass.append(' re')
                                    elif step == 'G': 
                                        bass.append(' mi')
                                    elif step == 'A': 
                                        bass.append(' fa')
                                    elif step == 'B': 
                                        bass.append(' so')
                                    elif step == 'C': 
                                        bass.append(' la')
                                    else:  
                                        bass.append(' ti')
                                elif fifths == 6:#4 F major
                                    if step == 'F': 
                                        bass.append(' do')
                                    elif step == 'G': 
                                        bass.append(' re')
                                    elif step == 'A': 
                                        bass.append(' mi')
                                    elif step == 'B': 
                                        bass.append(' fa')
                                    elif step == 'C': 
                                        bass.append(' so')
                                    elif step == 'D': 
                                        bass.append(' la')
                                    else:  
                                        bass.append(' ti')
                                elif fifths == 1:#5 G major 
                                    if step == 'G': 
                                        bass.append(' do')
                                    elif step == 'A': 
                                        bass.append(' re')
                                    elif step == 'B': 
                                        bass.append(' mi')
                                    elif step == 'C': 
                                        bass.append(' fa')
                                    elif step == 'D': 
                                        bass.append(' so')
                                    elif step == 'E': 
                                        bass.append(' la')
                                    else:  
                                        bass.append(' ti')
                                elif fifths == 3:#6 A major
                                    if step == 'A': 
                                        bass.append(' do')
                                    elif step == 'B': 
                                        bass.append(' re')
                                    elif step == 'C': 
                                        bass.append(' mi')
                                    elif step == 'D': 
                                        bass.append(' fa')
                                    elif step == 'E': 
                                        bass.append(' so')
                                    elif step == 'F': 
                                        bass.append(' la')
                                    else:  
                                        bass.append(' ti')
                                elif fifths == 5:#7 B major
                                    if step == 'B': 
                                        bass.append(' do')
                                    elif step == 'C': 
                                        bass.append(' re')
                                    elif step == 'D': 
                                        bass.append(' mi')
                                    elif step == 'E': 
                                        bass.append(' fa')
                                    elif step == 'F': 
                                        bass.append(' so')
                                    elif step == 'G': 
                                        bass.append(' la')
                                    else:  
                                        bass.append(' ti')
                                elif fifths == 7:#8  Cb major
                                    if step == 'C': 
                                        bass.append(' do')
                                    elif step == 'D': 
                                        bass.append(' re')
                                    elif step == 'E': 
                                        bass.append(' mi')
                                    elif step == 'F': 
                                        bass.append(' fa')
                                    elif step == 'G': 
                                        bass.append(' so')
                                    elif step == 'A': 
                                        bass.append(' la')
                                    else:  
                                        bass.append(' ti')
                                elif fifths == -1:  #9 Fb major 
                                    if step == 'F': 
                                        bass.append(' do')
                                    elif step == 'G': 
                                        bass.append(' re')
                                    elif step == 'A': 
                                        bass.append(' mi')
                                    elif step == 'B': 
                                        bass.append(' fa')
                                    elif step == 'C': 
                                        bass.append(' so')
                                    elif step == 'D': 
                                        bass.append(' la')
                                    else:  
                                        bass.append(' ti')        
                                elif fifths == -2:#10 Bb major
                                    if step == 'B': 
                                        bass.append(' do')
                                    elif step == 'C': 
                                        bass.append(' re')
                                    elif step == 'D': 
                                        bass.append(' mi')
                                    elif step == 'E': 
                                        bass.append(' fa')
                                    elif step == 'F': 
                                        bass.append(' so')
                                    elif step == 'G': 
                                        bass.append(' la')
                                    else:  
                                        bass.append(' ti')
                                elif fifths == -3:#11 Eb major 
                                    if step == 'E': 
                                        bass.append(' do')
                                    elif step == 'F': 
                                        bass.append(' re')
                                    elif step == 'G': 
                                        bass.append(' mi')
                                    elif step == 'A': 
                                        bass.append(' fa')
                                    elif step == 'B': 
                                        bass.append(' so')
                                    elif step == 'C': 
                                        bass.append(' la')
                                    else:  
                                        bass.append(' ti')
                                elif fifths == -4:#12 Ab major 
                                    if step == 'A': 
                                        bass.append(' do')
                                    elif step == 'B': 
                                        bass.append(' re')
                                    elif step == 'C': 
                                        bass.append(' mi')
                                    elif step == 'D': 
                                        bass.append(' fa')
                                    elif step == 'E': 
                                        bass.append(' so')
                                    elif step == 'F': 
                                        bass.append(' la')
                                    else:  
                                        bass.append(' ti')
                                elif fifths == -5:#13 Db major 
                                    if step == 'D': 
                                        bass.append(' do')
                                    elif step == 'E': 
                                        bass.append(' re')
                                    elif step == 'F': 
                                        bass.append(' mi')
                                    elif step == 'G': 
                                        bass.append(' fa')
                                    elif step == 'A': 
                                        bass.append(' so')
                                    elif step == 'B': 
                                        bass.append(' la')
                                    else:  
                                        bass.append(' ti')
                                elif fifths == -6:#14 Gb major
                                    if step == 'G': 
                                        bass.append(' do')
                                    elif step == 'A': 
                                        bass.append(' re')
                                    elif step == 'B': 
                                        bass.append(' mi')
                                    elif step == 'C': 
                                        bass.append(' fa')
                                    elif step == 'D': 
                                        bass.append(' so')
                                    elif step == 'E': 
                                        bass.append(' la')
                                    else:  
                                        bass.append(' ti')
                                else:  #15 Cb major 
                                    if step == 'C': 
                                        bass.append(' do')
                                    elif step == 'D': 
                                        bass.append(' re')
                                    elif step == 'E': 
                                        bass.append(' mi')
                                    elif step == 'F': 
                                        bass.append(' fa')
                                    elif step == 'G': 
                                        bass.append(' so')
                                    elif step == 'A': 
                                        bass.append(' la')
                                    else:  
                                        bass.append(' ti')
    print("Treble solfas:\n", treble)
    print("Bass solfas:\n", bass)

    odd_indexed_treble = treble[0::2]
    even_indexed_treble = treble[1::2]
    soprano_solfa.append(odd_indexed_treble)
    print("Soprano solfas:\n", soprano_solfa)
    alto_solfa.append(even_indexed_treble)
    print("Alto solfas:\n", alto_solfa)

    odd_indexed_bass = bass[0::2]
    even_indexed_bass = bass[1::2]
    tenor_solfa.append(odd_indexed_bass)
    print("Tenor solfas:\n", tenor_solfa)
    bass_solfa.append(even_indexed_bass)
    print("Bass solfas:\n", bass_solfa)

    flattened_soprano_solfa = flatten_and_join(soprano_solfa)
    flattened_alto_solfa = flatten_and_join(alto_solfa)
    flattened_tenor_solfa = flatten_and_join(tenor_solfa)
    flattened_bass_solfa = flatten_and_join(bass_solfa)
    
    return treble, bass, flattened_soprano_solfa, flattened_alto_solfa, flattened_tenor_solfa, flattened_bass_solfa