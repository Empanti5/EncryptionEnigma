# Kyle Pellerin Encryption program 13/11/2026

# after all password variables and default characters are created.
# we now have change the password into encryption. therefore apple becomes a
# length('apple') times 5 string variable. we now have to convert that into a 15
#character
# password, this is to shorten and make it more compact.

# To do this we take the raw password and compare the first and last letters ('a'
# and 'e').

# 'we now use [code] function to change according to each other.
# Example: 'ap' and 'pl' changes to 'bw' and then 'bw' and 'e' changes to 'bwe'.
# It must always result in the same unique combination.

# right here will be the code which uses the variables of whether it's an
# encrypt or decrypt. If encrypt process A will be used, else then process B.
#
# Process A:
#
# This is the same way in which it will now change the phrase.
# 'bwe' changes 'hello' by first focusing on the first letter 'h'. then by the
# same process [code] function 'bwe' will change into 'hfw' which will now focus
# the next letter 'e'. and so forth. This is so that duplicate letters like 'l'
# do not have the same encryption combination.
#
# Process B:
#
# This is the same way in which it will now decode the phrase.
# This is work because we are not changing the core flow of the program, only the
# application. Instead of changing single letters into 5 letters, we're doing the
# opposite - 5 letters into a single letter.
# 'bwe' changes 'hello' by first focusing on the first letter 'h'. then by the
# same process [code] function 'bwe' will change into 'hfw' which will now focus
# the next letter 'e'. and so forth. This is so that duplicate letters like 'l'
# do not have the same encryption combination.
#
# After display new phrase, either decoded or encoded.

import secrets
import hashlib
import hmac

def matlab_input(prompt):
    # MATLAB's input() evaluates what is typed. Here a number is read from the text.
    text = input(prompt)
    value = float(text)
    if value == int(value):
        return int(value)
    return value


def encryption():
    Start_Program = 1
    Sample_nospace = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz1234567890'
    Sample_withspace = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz1234567890 .,?!\'"-:;()'  # Letters, numbers, space and punctuation
    while Start_Program == 1:
        print('Type 1 for Encryption')
        print('Type 2 for Decryption')
        print('Please note, only use letters, numbers and . , ? ! \' " - : ; ( )')
        print('Spaces are permitted in passwords and phrases')

        # checks Encrypt or Decrypt values
        while Start_Program == 1:
            EncryptOrDecrypt = matlab_input('> ')
            if EncryptOrDecrypt == 1 or EncryptOrDecrypt == 2:
                Start_Program = 2
            else:
                print('Error, please type either 1 or 2')
        Start_Program = 1
        
        if EncryptOrDecrypt == 1:
            private_key = ''.join(secrets.SystemRandom().sample(Sample_nospace, 15))
            PrK_Check = 1
            while PrK_Check == 1:
                print('Type 1 to get new private key')
                print('Type 2 to reuse old private key')
                PrK_oldnew = matlab_input('> ')
                if PrK_oldnew == 1 or PrK_oldnew == 2:
                    PrK_Check = 0
                else:
                    print('Please type either 1 or 2')
            if PrK_oldnew == 1:
                print('Your private key is: ' + private_key)  # MATLAB had sp(...)
                print('Make sure to write this down somewhere safe!')
            elif PrK_oldnew == 2:

                PrKCheck = 0
                PrKCheck_loop = 1
                while PrKCheck_loop == 1:
                    PrKCheck = PrKCheck + 1
                    private_key = input('Input password: ')
                    if len(private_key) == 0:  # Empty password, ask again before checking characters
                        print('Please input a password of length 4 or greater')
                        PrKCheck = 0
                    while PrKCheck > 0:
                        if PrKCheck == 1:
                            PrKvar = [int(private_key[PrKCheck-1] == c) for c in Sample_withspace]
                        else:
                            PrKvar = [a + int(private_key[PrKCheck-1] == c) for a, c in zip(PrKvar, Sample_withspace)]
                        if PrKCheck == len(private_key):
                            if len(private_key) < 4:
                                print('Please input a password of length 4 or greater')
                                private_key = ''
                            if sum(PrKvar) == len(private_key):
                                PrKCheck_loop = 0
                                PrKCheck = -100
                            else:
                                PrKCheck = -1
                                print('Please input only letters, numbers and . , ? ! \' " - : ; ( )')
                        PrKCheck = PrKCheck + 1
        elif EncryptOrDecrypt == 2:
            PrK_oldnew = 2
            PrKCheck = 0
            PrKCheck_loop = 1
            while PrKCheck_loop == 1:
                PrKCheck = PrKCheck + 1
                private_key = input('Input password: ')
                if len(private_key) == 0:  # Empty password, ask again before checking characters
                    print('Please input a password of length 4 or greater')
                    PrKCheck = 0
                while PrKCheck > 0:
                    if PrKCheck == 1:
                        PrKvar = [int(private_key[PrKCheck-1] == c) for c in Sample_withspace]
                    else:
                        PrKvar = [a + int(private_key[PrKCheck-1] == c) for a, c in zip(PrKvar, Sample_withspace)]
                    if PrKCheck == len(private_key):
                        if len(private_key) < 4:
                            print('Please input a password of length 4 or greater')
                            private_key = ''
                        if sum(PrKvar) == len(private_key):
                            PrKCheck_loop = 0
                            PrKCheck = -100
                        else:
                            PrKCheck = -1
                            print('Please input only letters, numbers and . , ? ! \' " - : ; ( )')
                    PrKCheck = PrKCheck + 1
            

        # checks phrase for valid characters
        phraseCheck = 0
        phraseCheck_loop = 1
        while phraseCheck_loop == 1:
            phraseCheck = phraseCheck + 1
            phrase = input('Input phrase: ')
            if len(phrase) == 0:  # Empty phrase, ask again before checking characters
                print('Please input a phrase')
                phraseCheck = 0
            if EncryptOrDecrypt == 1 and len(phrase) > 9999:  # The length is stored as 4 digits
                print('Please input a phrase of 9999 characters or less')
                phraseCheck = 0
            while phraseCheck > 0:
                if phraseCheck == 1:
                    phrasevar = [int(phrase[phraseCheck-1] == c) for c in Sample_withspace]
                else:
                    phrasevar = [a + int(phrase[phraseCheck-1] == c) for a, c in zip(phrasevar, Sample_withspace)]
                if phraseCheck == len(phrase):
                    if sum(phrasevar) == len(phrase):
                        phraseCheck_loop = 0
                        phraseCheck = -100
                    else:
                        phraseCheck = -1
                        print('Please input only letters, numbers and . , ? ! \' " - : ; ( )')
                phraseCheck = phraseCheck + 1

                
        Public_Key = ''.join(secrets.SystemRandom().sample(Sample_nospace, 15))
        MessageCheck = 1  # 1 means the message is okay to decrypt, 0 means it is not
        if EncryptOrDecrypt == 2:
            # A message is the public key (15) + 5 letters per character + the tag (16).
            # So it must be at least 36 long, and the middle must divide by 5.
            if len(phrase) < 36 or (len(phrase) - 31) % 5 != 0:
                MessageCheck = 0
            Public_Key = phrase[0:15]  # Makes a copy of the public key at the front
            Tag = phrase[len(phrase)-16:len(phrase)]  # Makes a copy of the tag at the end
            phrase = phrase[15:len(phrase)-16]  # Keeps only the encrypted letters in the middle

            
        SetLetters = {'A': 'woseG'}
        SetLetters['B'] = '5Bduf'
        SetLetters['C'] = 'B3eOL'
        SetLetters['D'] = 'CqgED'
        SetLetters['E'] = 'ox9cg'
        SetLetters['F'] = 'xDzgY'
        SetLetters['G'] = 'AKG0X'
        SetLetters['H'] = 'hQtDa'
        SetLetters['I'] = 'hLprH'
        SetLetters['J'] = 'L9pcW'
        SetLetters['K'] = 'adHOk'
        SetLetters['L'] = 'VQ9zt'
        SetLetters['M'] = 'aBQTk'
        SetLetters['N'] = 'CnEdr'
        SetLetters['O'] = 's9gGU'
        SetLetters['P'] = 'RcJbg'
        SetLetters['Q'] = 'OErRp'
        SetLetters['R'] = 'XpwlA'
        SetLetters['S'] = 'vCwdT'
        SetLetters['T'] = '5lLtP'
        SetLetters['U'] = 'qjahn'
        SetLetters['V'] = 'lHOrb'
        SetLetters['W'] = 'z1ZPm'
        SetLetters['X'] = '7nHdo'
        SetLetters['Y'] = 'GDZN0'
        SetLetters['Z'] = 'I9Lr6'
        SetLetters['a'] = 'pVgYt'
        SetLetters['b'] = 'tPqWb'
        SetLetters['c'] = 'UyMaQ'
        SetLetters['d'] = 'XxuyN'
        SetLetters['e'] = 'v20fK'
        SetLetters['f'] = 'Thuzw'
        SetLetters['g'] = 'DeL1J'
        SetLetters['h'] = '02l3A'
        SetLetters['i'] = '1je4t'
        SetLetters['j'] = '49vot'
        SetLetters['k'] = 'e21iM'
        SetLetters['l'] = 'JHMeL'
        SetLetters['m'] = 'rhHbe'
        SetLetters['n'] = 'MZjn7'
        SetLetters['o'] = '62tDj'
        SetLetters['p'] = 'IBLY7'
        SetLetters['q'] = 'BVib1'
        SetLetters['r'] = '0HRhr'
        SetLetters['s'] = 'DLgWU'
        SetLetters['t'] = 'uG5ti'
        SetLetters['u'] = 'DbP4E'
        SetLetters['v'] = 'UGSc0'
        SetLetters['w'] = 'Fwn5h'
        SetLetters['x'] = 'lpDAg'
        SetLetters['y'] = 'YiwDU'
        SetLetters['z'] = 'De4tx'
        SetLetters['1'] = 'GnHsI'
        SetLetters['2'] = 'FO2t9'
        SetLetters['3'] = 'vMYFW'
        SetLetters['4'] = 'GSgOw'
        SetLetters['5'] = 'ralS8'
        SetLetters['6'] = 'eQLxv'
        SetLetters['7'] = 'vlTcD'
        SetLetters['8'] = 'oagsG'
        SetLetters['9'] = 'PTNMK'
        SetLetters['0'] = 'Er5Ti'
        SetLetters[' '] = 'gVzqS'
        # Punctuation codes, generated once with secrets and then fixed, like the codes above.
        SetLetters['.'] = '8wA61'
        SetLetters[','] = 'Ly3kk'
        SetLetters['?'] = 'Urngc'
        SetLetters['!'] = 'XfQtm'
        SetLetters['\''] = 'RSkTK'
        SetLetters['"'] = '365Qo'
        SetLetters['-'] = 'mcg4W'
        SetLetters[':'] = 'SLhqj'
        SetLetters[';'] = '7wBTo'
        SetLetters['('] = 'Kaei6'
        SetLetters[')'] = 'tKvFY'
        # Turns the private key and public key into a secret seed.
        # scrypt is deliberately slow, so every password guess costs an attacker time.
        # The public key (nonce) makes the seed different for every message.
        # The seed is never printed or saved.
        Seed = hashlib.scrypt(private_key.encode('utf-8'), salt=Public_Key.encode('utf-8'), n=16384, r=8, p=1, dklen=32)

        # Makes a separate key for the tag from the same seed.
        # The tag proves the message hasn't been changed and the password is right.
        MacKey = hashlib.sha256(Seed + b'mac-v0.8').digest()  # The version label means a message from another version fails the check
        if EncryptOrDecrypt == 2 and MessageCheck == 1:
            # Works out what the tag should be and compares it to the one sent.
            # compare_digest always takes the same time, so it can't be timed.
            CheckTag = hmac.new(MacKey, (Public_Key + phrase).encode('utf-8'), hashlib.sha256).hexdigest()[0:16]
            if not hmac.compare_digest(CheckTag, Tag):
                MessageCheck = 0
        if MessageCheck == 0:
            print('Wrong password or the message has been changed')

        # Makes a secret 15 letter key from the seed. Like the original program,
        # each letter picks which strhandle table is used in each pass.
        CryptedPassword = ''
        Numbers = b''
        NumberCount = 0
        Counter = 0
        while len(CryptedPassword) < 15:
            if NumberCount == len(Numbers):  # Makes 32 more numbers when they run out
                Numbers = hashlib.sha256(Seed + b'key' + Counter.to_bytes(4, 'big')).digest()
                Counter = Counter + 1
                NumberCount = 0
            Number = Numbers[NumberCount]
            NumberCount = NumberCount + 1
            if Number < 248:  # 248 = 4 x 62, so every letter is equally likely
                CryptedPassword = CryptedPassword + Sample_nospace[Number % 62]

        if EncryptOrDecrypt == 1:
            # Hides the length of the phrase.
            # Puts the length at the front as 4 digits (e.g. 0028), then adds random
            # letters to the end until the total is a multiple of 32.
            phrase = str(len(phrase)).zfill(4) + phrase
            while len(phrase) % 32 != 0:
                phrase = phrase + secrets.choice(Sample_withspace)

        # Changing phrase into encrypted or decrypting phrase.
        NumTotal = 0
        newphrase = ''
        NumPass = 1
        if MessageCheck == 0:
            NumTotal = -1  # Skips decrypting so a changed message is never shown
        while NumTotal > -1:
            NumTotal = NumTotal + 1
            IncrementSpacing = 0
            while IncrementSpacing < 5:
                IncrementSpacing = IncrementSpacing + 1
                Freq = ((NumTotal - 1) % 5000) + 1  # How many times strhandle handles the table. Reaches 5000 so exception rule is reached
                CryptTableSet = strhandle(Freq, CryptedPassword[NumPass-1], Seed, NumTotal, IncrementSpacing)
                NumPass = NumPass + 1
                SetTable = {'A': CryptTableSet[0]}
                SetTable['B'] = CryptTableSet[1]
                SetTable['C'] = CryptTableSet[2]
                SetTable['D'] = CryptTableSet[3]
                SetTable['E'] = CryptTableSet[4]
                SetTable['F'] = CryptTableSet[5]
                SetTable['G'] = CryptTableSet[6]
                SetTable['H'] = CryptTableSet[7]
                SetTable['I'] = CryptTableSet[8]
                SetTable['J'] = CryptTableSet[9]
                SetTable['K'] = CryptTableSet[10]
                SetTable['L'] = CryptTableSet[11]
                SetTable['M'] = CryptTableSet[12]
                SetTable['N'] = CryptTableSet[13]
                SetTable['O'] = CryptTableSet[14]
                SetTable['P'] = CryptTableSet[15]
                SetTable['Q'] = CryptTableSet[16]
                SetTable['R'] = CryptTableSet[17]
                SetTable['S'] = CryptTableSet[18]
                SetTable['T'] = CryptTableSet[19]
                SetTable['U'] = CryptTableSet[20]
                SetTable['V'] = CryptTableSet[21]
                SetTable['W'] = CryptTableSet[22]
                SetTable['X'] = CryptTableSet[23]
                SetTable['Y'] = CryptTableSet[24]
                SetTable['Z'] = CryptTableSet[25]
                SetTable['a'] = CryptTableSet[26]
                SetTable['b'] = CryptTableSet[27]
                SetTable['c'] = CryptTableSet[28]
                SetTable['d'] = CryptTableSet[29]
                SetTable['e'] = CryptTableSet[30]
                SetTable['f'] = CryptTableSet[31]
                SetTable['g'] = CryptTableSet[32]
                SetTable['h'] = CryptTableSet[33]
                SetTable['i'] = CryptTableSet[34]
                SetTable['j'] = CryptTableSet[35]
                SetTable['k'] = CryptTableSet[36]
                SetTable['l'] = CryptTableSet[37]
                SetTable['m'] = CryptTableSet[38]
                SetTable['n'] = CryptTableSet[39]
                SetTable['o'] = CryptTableSet[40]
                SetTable['p'] = CryptTableSet[41]
                SetTable['q'] = CryptTableSet[42]
                SetTable['r'] = CryptTableSet[43]
                SetTable['s'] = CryptTableSet[44]
                SetTable['t'] = CryptTableSet[45]
                SetTable['u'] = CryptTableSet[46]
                SetTable['v'] = CryptTableSet[47]
                SetTable['w'] = CryptTableSet[48]
                SetTable['x'] = CryptTableSet[49]
                SetTable['y'] = CryptTableSet[50]
                SetTable['z'] = CryptTableSet[51]
                SetTable['1'] = CryptTableSet[52]
                SetTable['2'] = CryptTableSet[53]
                SetTable['3'] = CryptTableSet[54]
                SetTable['4'] = CryptTableSet[55]
                SetTable['5'] = CryptTableSet[56]
                SetTable['6'] = CryptTableSet[57]
                SetTable['7'] = CryptTableSet[58]
                SetTable['8'] = CryptTableSet[59]
                SetTable['9'] = CryptTableSet[60]
                SetTable['0'] = CryptTableSet[61]
                IncrementLetters = 1
                while IncrementLetters < len(Sample_withspace) + 1:
                    NewLetter = SetLetters[Sample_withspace[IncrementLetters-1]]
                    CryptedLetter = SetTable[NewLetter[IncrementSpacing-1]]  # Makes a copy of the letter to be replacing.
                    FollowingLetters = NewLetter[IncrementSpacing:len(NewLetter)]  # Makes a copy of the ending letters
                    BeforeLetters = NewLetter[0:IncrementSpacing-1]  # Makes a copy of the letters occuring before the swapped letter
                    NewLetter = BeforeLetters + CryptedLetter + FollowingLetters
                    SetLetters[Sample_withspace[IncrementLetters-1]] = NewLetter
                    IncrementLetters = IncrementLetters + 1
            # Mixes the 5 positions of every code so they affect each other.
            # Each letter becomes its number (A = 0 ... 0 = 61), each position is
            # added into the next, and the last is added back into the first.
            # It can always be undone, so every code stays different.
            IncrementLetters = 1
            while IncrementLetters < len(Sample_withspace) + 1:
                NewLetter = SetLetters[Sample_withspace[IncrementLetters-1]]
                MixNumbers = [Sample_nospace.index(Letter) for Letter in NewLetter]
                MixNumbers[1] = (MixNumbers[1] + MixNumbers[0]) % 62
                MixNumbers[2] = (MixNumbers[2] + MixNumbers[1]) % 62
                MixNumbers[3] = (MixNumbers[3] + MixNumbers[2]) % 62
                MixNumbers[4] = (MixNumbers[4] + MixNumbers[3]) % 62
                MixNumbers[0] = (MixNumbers[0] + MixNumbers[4]) % 62
                SetLetters[Sample_withspace[IncrementLetters-1]] = ''.join(Sample_nospace[Number] for Number in MixNumbers)
                IncrementLetters = IncrementLetters + 1
            if EncryptOrDecrypt == 1:
                Selected = phrase[NumTotal-1]
            elif EncryptOrDecrypt == 2:
                Constant = (NumTotal*4) - 4
                try:
                    if NumTotal + Constant + 4 > len(phrase):
                        raise IndexError('Index exceeds the number of array elements')
                    Selected = phrase[NumTotal+Constant-1:NumTotal+Constant+4]
                except IndexError:
                    NumTotal = -1
                    # Reads the length at the front, then removes it and the random letters at the end.
                    if newphrase[0:4].isdigit():  # The length must be 4 digits
                        PhraseLength = int(newphrase[0:4])
                        newphrase = newphrase[4:4+PhraseLength]
                        print('New phrase: ')
                        print(newphrase)
                    else:
                        print('Wrong password or the message has been changed')
            if EncryptOrDecrypt == 1:
                newphrase = newphrase + SetLetters[Selected]
            elif EncryptOrDecrypt == 2:
                Increment = 1
                while Increment < len(Sample_withspace) + 1:
                    if SetLetters[Sample_withspace[Increment-1]] == Selected:
                        newphrase = newphrase + Sample_withspace[Increment-1]
                    Increment = Increment + 1
            if NumPass == 16:
                NumPass = 1
            if NumTotal == len(phrase):
                NumTotal = -1
                Tag = hmac.new(MacKey, (Public_Key + newphrase).encode('utf-8'), hashlib.sha256).hexdigest()[0:16]  # Tag for the public key and encrypted letters
                print('New phrase: ' + Public_Key + newphrase + Tag)


def seedtable(Seed, NumTotal, IncrementSpacing, CryptTable):
    # Written with AI help for Kyle Pellerin's cipher.
    # This function moves the starting positions of a strhandle table using the seed.
    # It gives a fresh order for every character (NumTotal) and pass (IncrementSpacing),
    # so no table is reused. The same inputs always give the same order, so
    # decryption can rebuild it exactly.
    #
    # The hash gives numbers from 0 to 255. Each number decides which two
    # letters to swap (Fisher-Yates shuffle), starting from the last letter.
    CryptTable = list(CryptTable)
    Position = len(CryptTable) - 1  # Starts at the last letter
    Numbers = b''
    NumberCount = 0
    Counter = 0
    while Position > 0:
        if NumberCount == len(Numbers):  # Makes 32 more numbers when they run out
            Numbers = hashlib.sha256(Seed + NumTotal.to_bytes(4, 'big') + IncrementSpacing.to_bytes(1, 'big') + Counter.to_bytes(4, 'big')).digest()
            Counter = Counter + 1
            NumberCount = 0
        Number = Numbers[NumberCount]
        NumberCount = NumberCount + 1
        Limit = 256 - (256 % (Position + 1))  # Numbers at or above this would make some swaps more likely than others
        if Number < Limit:
            Swap = Number % (Position + 1)  # Picks a letter from position 0 up to the current position
            FirstLetter = CryptTable[Position]  # Swaps the two letters
            CryptTable[Position] = CryptTable[Swap]
            CryptTable[Swap] = FirstLetter
            Position = Position - 1  # Moves to the next letter down
    return ''.join(CryptTable)


def strhandle(freq, TargetLetter, Seed, NumTotal, IncrementSpacing):
    # Kyle Pellerin 23/05/19
    # This function is designed to handle a string
    # and transform it uniquely but also in a reproducable fashion.
    # This is so it can be replicated reliably. Variable 'freq' is used
    # to determine how many times the function will handle the string.
    # Therefore x is used it will produce the same resulting string everytime.
    # However through testing, this function does not perfectly produce every
    # combination for the string.
    # String to be transformed.
    if TargetLetter == 'A':
        CryptTable = 'Ew8dre6LosiTc19bC5hjHKvMYBpFWqSP07OlAINX2fGJUDngaQzxtuykRmZ34V'
    elif TargetLetter == 'B':
        CryptTable = 'IAPtZnfrS7MGJExwasyjD39YzikKQHWu2bCXpVh86cUBglON1TvFoL4qdm5Re0'
    elif TargetLetter == 'C':
        CryptTable = '2HFvaWjq6KM1YGtDSZPA5kRidX7hLzmryoClNwsugVn0TEBf3c4p8eJ9xIbOUQ'
    elif TargetLetter == 'D':
        CryptTable = '7hbpJFqCu1M83ZK9zSTclevxRO6WgXVEmHijfNDkrLQ2wn5sPdIy40aoGUBYAt'
    elif TargetLetter == 'E':
        CryptTable = 'pvOJLP7obVUqn8ziCuBXWTSt0MDya4NZlGsRrKAjHxfdIkY1w92e6m3cEQF5hg'
    elif TargetLetter == 'F':
        CryptTable = 'btrofLMXhzU2HNpqewgnJYyIkvjmAiGW1KEu8cx40s9Q6Dd7Pa53lZFOBVCRTS'
    elif TargetLetter == 'G':
        CryptTable = 'V5xvtDpr3TfhukN2wq1o8aA4mFLZ7REgWzBQMiYJb6HOyXdj9lS0KCUnGcesPI'
    elif TargetLetter == 'H':
        CryptTable = 'QPSnIi7yWNHvhmALRf9KtDeqVl8aYXzCBj3MJpG41rO5u0xZsEUgTkc62odbwF'
    elif TargetLetter == 'I':
        CryptTable = '5cTfNXvJqyMYWQxtK1DaSwFegpOB3UEoR76zr9bZHhd4LnC8VIusm0AlGiP2kj'
    elif TargetLetter == 'J':
        CryptTable = 'P6WEQrNI2R09BCM5aGXfikF3psgSjqo4bVLemdOYnTl8vHxwzuKZDJhcyUAt71'
    elif TargetLetter == 'K':
        CryptTable = 'HbNUiCrO4oE8c1e9WKxZmMugnBVD7qz0Xkty6a2SIhJAQsjvRPFTfdwLY5G3lp'
    elif TargetLetter == 'L':
        CryptTable = 'dwOyuXaI5SqlKBR3g8rFnNxtJU1eAsV0jLG9okHhfWEviCTpmbYD476c2QPZMz'
    elif TargetLetter == 'M':
        CryptTable = 'C3Qwq5ioXN1BYUEFTekbH4gLf926WltR0a7cOGZnupPdxhzm8MIyVDJsSAjKrv'
    elif TargetLetter == 'N':
        CryptTable = 'zfLyEWYi9vxKcwoHS7lV5GJjag6dCpr12ebkQNnZ840sXFIuOqThtBDR3UAPmM'
    elif TargetLetter == 'O':
        CryptTable = 'WgkmF9b1QKOVNj0ISLnCdf45xM2zTE8iZaR7wh3DqetuyYHPsB6roAGlXUvJpc'
    elif TargetLetter == 'P':
        CryptTable = 'dfSvL8OU4FzghyQRHWujK9lqZMkPimnA7YJ1wVBoeXxTC50sp2N3btar6EcGID'
    elif TargetLetter == 'Q':
        CryptTable = 'gAuzZHF1oy9UERJYdnla3tjw84BcWqNCSXxKG05rkpVOe7fTviL62MhQPbmDsI'
    elif TargetLetter == 'R':
        CryptTable = 'AiMTGP6VIhSUZsOBtWEojLlf4Ja5yR1w2YcN8DndC9bQvHg73u0kKreqpXxmFz'
    elif TargetLetter == 'S':
        CryptTable = 'TkR3i2hcQUmyHMjA1wLGbDstFqN9OavWJXpSngIVlEx674uP0oZY5rKBdCzf8e'
    elif TargetLetter == 'T':
        CryptTable = 'Cphj2Yu56ImZgeNlSH4POFMkbA3v8fGEXTxcnJKqRUidLr7wVaWsoQB9zy1tD0'
    elif TargetLetter == 'U':
        CryptTable = 'tc2WsI4nCX61HEb5dZLqBlAJGONDmFTKzj8p7UeiwuYVyvMgrh3Roa9SPQ0kxf'
    elif TargetLetter == 'V':
        CryptTable = 'GVEfp4oYRuKC57NFzni8dO0h3SgyTtrke9LvQMJ6UWbqxHPcZAmlj1IsDXw2Ba'
    elif TargetLetter == 'W':
        CryptTable = 'hDczMwoivFuRLN26WUgCtAnIplH0ByadQ4Z8s5q9eOrE1xSfJKj7G3XPYVbTkm'
    elif TargetLetter == 'X':
        CryptTable = 'x3QyBl6jz19Rw7I8G0feYZaMEUkNtcs4hCOH2FpmX5bqnAiKJuVvPrDgoWSTdL'
    elif TargetLetter == 'Y':
        CryptTable = 'exaL6orhMONImvWK2yVYzQtB0Z3gUp75jnw81kiXDEbufSsqF4GCJA9dTlHPRc'
    elif TargetLetter == 'Z':
        CryptTable = 'dQCh2RVYfK9wGHDkpoe4q7WPMTNjFl0XBESJgca53rimOLt8zInAxsv1u6ZbUy'
    elif TargetLetter == 'a':
        CryptTable = 'mckXR4GfMsj6IiQYqPD3nCOLw2W7Tad51xV9egZSFAHtlyrzBUpNJuhKvb0E8o'
    elif TargetLetter == 'b':
        CryptTable = '3VUR5gAmC1MIsWKPYJ4HkDLnxcyhdev6GraZ9bjFSpTqQE7iz0NwXuol8t2OfB'
    elif TargetLetter == 'c':
        CryptTable = 'CUt2SORM87PHJh4Ek31F5wXfasnDo9IWAvKuec0zyQTmbYlrBdi6gxZpqNGVjL'
    elif TargetLetter == 'd':
        CryptTable = 'aekOY4AgGXySP95EJ1qFoIsxrMmnLU6bHZWV2pcR7NhitBdufQjDTCl83zKw0v'
    elif TargetLetter == 'e':
        CryptTable = 'pgMdYJI4nSl2zfRwVvxoQD5TPEA3bNC19ujhUemWaLqFZstB6X70kiHKO8Gcry'
    elif TargetLetter == 'f':
        CryptTable = 'mhs6BT1vWPxCFbDGE3w8HYK5M4JROSL9oVi7zegyulZQpadAnkqNtrjUfX0Ic2'
    elif TargetLetter == 'g':
        CryptTable = 'n9oRgmBQLKlYwGX57prDcMTi4VUHWFhvkC1dbjs86Pu2eOEJxqIzNSyfZa3At0'
    elif TargetLetter == 'h':
        CryptTable = 'jrETZ1mdUFzHWunPXcgA5KR2sVwICYeQ8xlft3NJL4vy0iSBqbaDM7phk6GO9o'
    elif TargetLetter == 'i':
        CryptTable = 'e21Zk0chbFOaAtDpQWzrN5UX84PRCnKigvGY6TwLj9JSImyB3qfoVd7MsEuHlx'
    elif TargetLetter == 'j':
        CryptTable = '9sncVjBw8IFOhCEYfRSZA6aDm2uXUrL0N45pliGg37dvK1zWbHxTqoPQeJytkM'
    elif TargetLetter == 'k':
        CryptTable = 'ktbKu45WPInchXrN2pQ6JoYdO3zfSLABx1Gj7Ui90CqMZlygeTRvw8aVFHDEsm'
    elif TargetLetter == 'l':
        CryptTable = 'Wr2wlRsnmVGJUiT3aEgvNS6uyYtHDhL18ZQ7oCezAjpfIxkB9qKXMP5FO0d4cb'
    elif TargetLetter == 'm':
        CryptTable = 'dAeKM0b5cNRLyDZEo2WtQSUg84au6CwJH9Gf3hPXOqFpns1VjvrlTiYBzmxI7k'
    elif TargetLetter == 'n':
        CryptTable = 'Qae7Cb2GfB1AEKDuZ3dyXcz4FLqJMgkoOIU5sRwrPxTvi8jhSYVt0p9lNnWm6H'
    elif TargetLetter == 'o':
        CryptTable = 'uitIcMemJZAlL4yvfQU0Xz2j3OYFVWwokK58CabsnqhGd19RgxTNPrpHESD76B'
    elif TargetLetter == 'p':
        CryptTable = 'PIGbDnsViHm0qC8MFagjYQwhoT7x1rc2RlkvE49OZBS6Jeu5KLUdpXtyNz3fAW'
    elif TargetLetter == 'q':
        CryptTable = 'f2I4wCvAdqymp9hrNHxtcKT5Enae6S3VuF8DlRLikGsWYQjUgPJ7ZBbM0zo1XO'
    elif TargetLetter == 'r':
        CryptTable = 'PskGQi6I0Zo32XyErdc5DWHvROjB1hnF8mLewpfKqlAuYxgJNTt4CzMbU7SaV9'
    elif TargetLetter == 's':
        CryptTable = 'lfaDJH1x2YQVb963jnroet4ZhRBTGmI5EuCL0wOsFNcMkWzqU87AySKdgiXpPv'
    elif TargetLetter == 't':
        CryptTable = 'uza6m8XAplrNPI1dc4E9yCieUbHGQYSxjgM2W3Ot0q5DBFsVnJvhKRfZTLo7kw'
    elif TargetLetter == 'u':
        CryptTable = 'QexKRmL5nX9gqwr8EoHhC3kMzpfAlY7aByic4tbvFOPN1djU2SDJZITsWGu6V0'
    elif TargetLetter == 'v':
        CryptTable = 'gPi0qwtark8bIjJpXofWUz4NH576vZlR9FShxE3VnOYCeAdLB2sTmD1yMGKuQc'
    elif TargetLetter == 'w':
        CryptTable = 'JT4Bx0cUiIXhOpMyKQurERLaVPm1gAe8of9jlq6wsNd53kWD7C2SvzYnGZFbHt'
    elif TargetLetter == 'x':
        CryptTable = 'KgB2Nz3pXVGhfAnoEs8P6Dk5uCYRa0TFqZvUiSWJ9j4lMxet7Qrbm1LHIydwcO'
    elif TargetLetter == 'y':
        CryptTable = 'T7fjwcb4dDeM6kVFXruHlE8qAWRp3a2vUIGCYPxZ0tJhsiLy15BzmSN9KQngOo'
    elif TargetLetter == 'z':
        CryptTable = 'qHSmUcOI10YezhignvLauVQkA4NTxMEprJyZKDlC9fdGs5wR8XBto7b2WP6Fj3'
    elif TargetLetter == '1':
        CryptTable = 'CcM7Z9wxmlXLAjnDuP2FRdz4TJiBt8kgaQGs1YpHNVOKUe350yvorSbfIWqEh6'
    elif TargetLetter == '2':
        CryptTable = 'hqWwl7BpQvZmLr6H8obRF1O2fiXM4eKyjzsCD9NGkanTI0xEJY5UuVPdct3ASg'
    elif TargetLetter == '3':
        CryptTable = 'K9SBZ1F8dx34CyjgceNoUwtvME70YHpDukOshzRJmXlPLIbn6W5TqQGVfi2rAa'
    elif TargetLetter == '4':
        CryptTable = 'Qs0CykhfKMOrPc6dW7V9oNpBFTzYxSUHGn5IJEa2qej1Z4vAbLDg8l3RmtiXwu'
    elif TargetLetter == '5':
        CryptTable = 'DLuYd3mTwMCZfcoil1JNrvpa9FG0t5BHyKIj7znPXhbEUQWkOVR4SA826sqegx'
    elif TargetLetter == '6':
        CryptTable = 'fNDcLwPCg6QmpZxkHedKbrTXvEoMs7RI1YF3A0US8iOWat5JyquVjh9lBGz2n4'
    elif TargetLetter == '7':
        CryptTable = 'zkNxhnBEitVGawFL4cTXrCIpQDofKyRO58HM3lqdJ9Zems1U0YjuW72gvS6bPA'
    elif TargetLetter == '8':
        CryptTable = 'BsfvG5Nwg2IeOMJ4CuzLbahYHWQmTEDqxod0AUXRk7nK3j1Ppl6rFZycS8iV9t'
    elif TargetLetter == '9':
        CryptTable = '24DJoLOT0EzlwsSZ5aY89kKGHPmQ3gvUBrNnhIWRfM7uc6etVFxbpdyCqXA1ji'
    elif TargetLetter == '0':
        CryptTable = 'udA6Qwc2hJgP8aqWCyj0zXMeVGLnkDUOftTRm35HsIFSip9l7NBYob1Krvx4EZ'
    # Moves the starting positions of the table using the secret seed.
    # This is fresh for every character and pass, so the table is never reused.
    CryptTable = seedtable(Seed, NumTotal, IncrementSpacing, CryptTable)
    # All variables used are set to zero before loop. This is so function works
    # the first time as well as the later instances.
    RotationCount = 0
    Increment = 0
    CryptTableCopy = CryptTable
    TransferCount = 0
    TransferCountTotal = 0
    ExceptionRule = 0
    TransferCount2 = 0
    ResultCount = 0
    StartProgram = 1
    while StartProgram == 1:
        # Rotating end data
        Increment = Increment + 1  # Increment now equals 1 but will also work for later generations
        FirstLetter = CryptTable[0:1]  # Makes a copy of the first letter
        CryptTable = CryptTable.replace(CryptTable[0:1], '')  # Erased first letter of CryptTable
        CryptTable = CryptTable + FirstLetter  # Joins the ex first letter to the back of the new string.
        ResultCount = ResultCount + 1  # Since new string has formed. Counts by 1 generation
        if ResultCount == freq:  # If RotationCount equals freq, result can be produced
            Result = CryptTable
            StartProgram = 0  # Breaks loop
        RotationCount = RotationCount + 1  # Counts by 1
        # If the ResultCount equals the length, all possible combinations for moving one letter
        # left has been achieved. Therefore we now must move a letter by two
        # steps or more. Once we transform it by two or more steps. we then can
        # transform that by length(str) amount again resulting in new combos.
        if RotationCount == len(CryptTable):
            # Incremental counters.
            TransferCount = TransferCount + 1
            TransferCountTotal = TransferCountTotal + 1  # On first occurence only. CryptTableCopy is used to 'save' the previous string.
            if TransferCount == 1:
                CryptTableCopy = CryptTable
            CryptTable = CryptTableCopy  # Loads previous state.
            FirstLetter = CryptTable[0:1]  # Makes a copy of the first letter
            FollowingLetters = CryptTable[TransferCount+1:len(CryptTable)]  # Makes a copy of the ending letters
            CryptTable = CryptTable.replace(CryptTable[0:1], '')  # Erases first letter
            BeforeLetters = CryptTable[0:TransferCount]  # Makes a copy of the letters occuring before the swapped letter
            CryptTable = BeforeLetters + FirstLetter + FollowingLetters  # Creates new string
            ResultCount = ResultCount + 1  # Since new string has formed. Counts by 1 generation
            if ResultCount == freq:  # If RotationCount equals freq, result can be produced
                Result = CryptTable
                StartProgram = 0  # Breaks loop
            RotationCount = 0  # Resets the rotation count so all possible occurences can occur.
            if TransferCountTotal == 1:  # First time creates containers map, all others add to set.
                SetOrgs = {TransferCountTotal: CryptTable}
            else:
                SetOrgs[TransferCountTotal] = CryptTable
            if TransferCount == len(CryptTable) - 2:  # This is the amount of occurences a letter can move between letters besides the first and last
                TransferCount = 0  # Resets Variable
                TransferCount2 = 1  # Sets variable

            if TransferCount2 == 1:  # Once exception rule does all formations for the string. It will reset TransferCount2
                ExceptionRule = ExceptionRule + 1

                # Adds further transformations into set
                CryptTable = SetOrgs[ExceptionRule]
                CryptTableCopy = CryptTable

                FirstLetter = CryptTable[0:1]  # Makes a copy of the first letter
                FollowingLetters = CryptTable[TransferCount2+2:len(CryptTable)]  # Makes a copy of the ending letters / was +1

                CryptTable = CryptTable.replace(CryptTable[0:1], '')  # Erases first letter
                BeforeLetters = CryptTable[0:TransferCount2+1]  # Makes a copy of the letters occuring before the swapped letter / added +1

                CryptTable = BeforeLetters + FirstLetter + FollowingLetters  # Creates new string

                ResultCount = ResultCount + 1  # Since new string has formed. Counts by 1 generation

                if ExceptionRule % (len(CryptTable) - 1) == 0:
                    TransferCount2 = 0

                if ResultCount == freq:  # If RotationCount equals freq, result can be produced
                    Result = CryptTable
                    StartProgram = 0  # Breaks loop
    return Result


if __name__ == "__main__":
    encryption()










            
        
