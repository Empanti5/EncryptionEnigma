# EncryptionEnigma
Encryption Program that uses rolling codebook to cipher.

This is a password-based, authenticated, polyalphabetic substitution stream cipher. That outputs only plaintext characters

Input permitted "ABCDEFGHIJKLMNOPQRSTUVWXYZabcedfghijklmnopqrstuvwxz1234567890 " (Note space character is permitted)
Output "ABCDEFGHIJKLMNOPQRSTUVWXYZabcedfghijklmnopqrstuvwxz1234567890"

DISCLAIMER:

Encryption program is a passion project of mine over a decade. 

Was built for fun and is not meant to be used commercially or for any sensitive data. 

Current KNOWN vulnerabilities is that there is no date or message number attachment to the message,
meaning that the cipher text could be intercepted and replayed back to the recipient as if it was 
sent by the USER. One way to fix this is to include the date at the start of the encrypted message
so that the receiver knows when it was sent.

Weak passwords are a vulnerability. Recommended to use the inbuilt function that spits out a 15
character random password. 

In v0.4.2 there exists two versions. 32 size bands and 64 size bands. 32 size hides less of the text
length but outputs less data. 64 size hides more but outputs much more data. Both user and recipient
must use the same version. 

In this exercise, it is assumed the user and recipient somehow safely determine the password before hand.
Using the same password to exchange messages safely over a monitored channel. 

This encryption program was made with the idea in mind that the only way to crack the cipher text is 
to brute force the password. Using the inbuilt function of 15 characters, the time taken to do so is
not feasible. According to claude, if the attacker had 1 billion graphics cards with 10 trillion guesses
a second. The time taken would be 190,000 years. 

There could be shortcuts that reduce this time taken, I have hit the limit myself on how much i can
improve without 3rd party analysis.

Assuming it is strong, the target would be the place recorded for the password. ie. a piece of paper
or a file on a computer rather than brute forcing the cipher. 


FEATURES included are padding to hide the length, uses of hash and MAC to improve security and 
authentication of receiver. 

Punctuation isn't included in this cipher, maybe I will add it if I can be bothered.


There is also a strhandle function left in as that was used in previous versions that are no longer used. I personally was proud of this function but it was predictable and had a vulnerability that
could be exploited so was cut out when implementing shuffle feature. 

This cipher also isn't practicable as it converts data but multiplying it by 5. So if a conversion of this cipher were to be used to encrypt data, 10mb of data would turn into 50mb of data. It's only real use is so conversation over the web.

NOTE: If your computer or device is being monitored while typing the password, that is a way that your exchanges can be cracked. Ie. viruses, bugs, using machines not owned by you. etc.



To try the encryption program v0.4.2 32bit. Use private key "xHDA5VYgIR9wzfr" for cipher:

EHcjWfsinFm2D8PySyAWp2ePTdWAUscLDF7Siu2y63l1K1S7YUiUTUhH4ias7G3scVPw0mxeJd2t177CN2lzWmLa5jlpSaqfJrmQeglxEqrHBFLX4IevIO0ZYm0L4SbhpVYaIGnMFvF2BncC52cKyRklOUkHycQZUUcTd6CnnV0Cz591ApV4qRhpvdSFrOWGZ7oxSOktPVruneI1Q4oLr8oWprg0ABfQcZEESs05Q3ZFTEG0QbdMvC1TDA4jHzpJOBlBRV6LTeKADKHLmNbYnkbGLf55O27A9KwKtpZlc3KuhBXA0RwHi7QAy5pXt6xtgpLTISEqDOiyUJPkdRK849zJpiD66RTD2epS0ipbFRLTqDX4IffYSQtKEp1LMIOFAX1SN3WWsIcCbT8EtVC0LvkSD6S5kVNhKpo4EuTbGJEqWjAc6rqL34rPPfMgmcnVlAwiMoh4XMfeZ8kEXdgcWzONl3f7P1gkCDjmlNBnpU11IMsiPnmQDdFBSFdOt6Qb963C7FZyopZTwkqqd4GQxjRxpm47POLBP9Mgp18ZmKkZXYenqgPjp0oxSCS67bldnjullDWviLOkxpz0Zfb0TToWJZqOpzTP7614umU3J3v7GoblklEpWtkZwUN9OigCBPHhyrX2UX6GXieOcD9sv62SJT4c4XT8SvNDX4K6salRUcqdr9AAwT2Rfk35NrgnWjqYJy0EpJ2XBXquRyQipKHgcYpp5N4Z1ip340CPA53nQFpxcROzYFkXh1LMRnnChIFCuOd0QZTx7OzTAormEptm7cgSk9EqB5m9HlWAb67bIO9aIF1udFKDy4fpsLpf1PE2WP7i4jMtCfLxG1kARcig9Bynt3ko2325oUNODLO8Z9LAaA6myxCy3TZryUS3QwEDxXljIjK7KVe15MahbaFEFNjzWp3A8OmlcNiqGF02xyJ59isNSZf51PGpJ4unwC0HNK3Eamd0ZPybMXX4Aq379ECXhh49nEORrMMQtlgWAMJvPrzPR7BV0nYgVBTtvaISN45RIICi9vd8fGDbOrd61VBj3GfJ5OXPRyE7FBR0f9wldSQy03gvlmR1di7tLR6wbkbPsHr7lCguyHop2gcypVqNvy55a6P3RcFdptmxPtKr4QzrFENNwznWPiaVhkodiO3UH0ygOyz1AcvBqybUQM1DsWXt5XH0sDu3sLkn9g37UwHO9g66Shm2jIo1DIfmOCJ2EHiVVGoM7dsgYhEWOhBxftYNPWEZA4eAhpYTSaT7IasRO8M2d6WS8qbtlvkwWdBP2cB6HbP3vrCTM7FvZdT4tRcmZRBxsikA9nPrp7aLAI4ccLsmCz7JXrA8p6MXHDEoDUnZnpR0DjUz4UB9534VeGRY66a0SUycQ2cibjcZrcMtGgir90Tme7fnIi8wvpw19BLElKLUb1bwLClfxiB0LuzZUvzROVA7ynozIWfuyEfICUDs2rQXUfPciodb692He1VyXGtv5sapvtoR3lhnzhTYe2ms1sPRLDibMoJE8lHyu4SvU6ZiSEFzSLN1aZwR5xPUjF3NKiia69G5Gn9AOONYFr5jMrJmY0uqW0TKK8GmkN3JLCjjMGs9K0sGbkU3YmTemMjeEka0mMGZsRum3biGJOKYDrzAoIQGpXHXw08F7EyxrPYRePIpqWueUx8MHEH0sEgRupxyNRPLxwGyzthyle3vuFg7ZxlMalHHFVrb0c6WRZIipCIvkcMcOQhm9l2Dt4ssmobzMq10PwLDLsuCBVyUApg25kihdbWa8290b1cac478542
