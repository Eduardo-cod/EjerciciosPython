#This program demonstrates how to access values in a dictionary and how to handle missing keys.
alien_0 = {'color': 'green', 'speed': 'slow'}

#Here we access the value associated with the key 'points' in the alien_0 dictionary. Since 'points' is not a key in the dictionary, this will raise a KeyError.
#print(alien_0['points'])

#Here we use the get() method to access the value associated with the key 'points'. If 'points' is not found in the dictionary, it will return the default value 'No point value assigned.' instead of raising an error.
point_value = alien_0.get('points', 'No point value assigned.')
print(point_value)