"""
*** Ceaser cipher , take as input a text to be encrypted or decrypted depending on the method inputted by the user.
       Ceaser cipher works as follows:
         1.Specify the method ( available methods: "encode" or "decode") - taken as string input
         2.Takes user input text
         3.Specify the shift number ( how much the alphabet has to shift in order to encrypt or decrypt the message)
         4.Algorithm starts by looking for each character in the text input and look for the new position of the alphabet
           - if a character is not a letter, it is appended as-is to the result
           - the algorithm also checks not to get out of the limits of the alphabet list by searching the new_position
                    mod 26 , assuring the inferior and top limits of the list

        5. Each shifted letter is taken from the alphabet and appended to the processed_text list and transformed to string
"""

import string

#All the English alphabet from ascii into lowercase
alphabet = list(string.ascii_lowercase)

def cesar(input_text,shift_amount,method):
    if method not in ('encode','decode'):
        raise ValueError(f'Invalid method {method}. Use "encode" or "decode"')
    processed_text = []
    for letter in input_text:
        if letter.lower() not in alphabet:
            processed_text.append(letter)
            continue
        position = alphabet.index(letter.lower())
        if method == 'encode':
            new_position = (position + shift_amount) % 26
        else:
            new_position = (position - shift_amount) % 26
        processed_text.append(alphabet[new_position])
    return ''.join(processed_text)



#Get the shift number
def get_shift():
    while True:
        try:
            shift = int(input("Type the shift number: "))
            break
        except ValueError:
            print("The value entered is not a number, please try again...")
    return shift



if __name__ == '__main__':
    direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n")
    available_operations = ['encode','decode']

    while direction not in available_operations:
        print("The only two available operations are ENCRYPT or DECRYPT, please try again...")
        direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n")

    while True:
      print(f"Method: {direction}\n")
      text = input("Type your message: (or 'quit' to exit): \n")
      if text.lower() == 'quit':
          break
      shift = get_shift()

      processed_text = cesar(text,shift,direction)

      if direction == 'encode':
          print(f"Encrypted text: {processed_text}")
      else:
          print(f"Decrypted text: {processed_text}")













