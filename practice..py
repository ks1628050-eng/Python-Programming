letter = '''Dear <|NAME|>,
You are selected! <|DATE|> is the date.
'''
print(letter.replace("<|NAME|>", "Alice").replace("<|DATE|>", "2024-07-01"))