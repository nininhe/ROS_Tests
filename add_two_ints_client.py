#!/usr/bin/env python3

from __future__ import print_function

import sys
import rospy
from beginner_tutorials.srv import AddTwoInts

def add_two_ints_client(x, y):
    rospy.wait_for_service('add_two_ints') # just runs if srv add_two_ints is available
    try:
        add_two_ints = rospy.ServiceProxy('add_two_ints', AddTwoInts) # add_two_ints is a handle that calls the serviceproxy function
        resp1 = add_two_ints(x, y) # this and the following line calls the handle (as a function)
        return resp1.sum # returns the sum of the numbers.
    except rospy.ServiceException as e:
        print("Service call failed: %s"%e)

def usage():
    return "%s [x y]" % sys.argv[0] # the sys.argv is set as the string [x y] once it receives the values (string x and y)

if __name__ == "__main__": 
    if len(sys.argv) == 3: # len reads the elements in a list. jus like we've seen before, our sys.argv list needs to have 3 elements!
        x = int(sys.argv[1]) # following the condition, x goes from string value to int.
        y = int(sys.argv[2]) # following the condition, y goes from string value to int.
    else:
        print(usage()) # if the condition is not followed, will print the usage function and its elements
        sys.exit(1) # the system will cease.
    print("Requesting %s+%s"%(x, y)) # printing n value replacement! the %s strings will be replaced w/ x and y values (which are given by the user)
    print("%s + %s = %s"%(x, y, add_two_ints_client(x, y))) # another replacement similar w/ ln 28, but now 


# the command "rosrun pkg_name add_two_ints_client.py" must be run aside of two numbers (as it said in the title of the service).
# rosrun pkg_name add_two_ints_client.py 6 7 
# with it, the add_two_ints function in the server.py will do the sum of the values, and client.py returns to the user:
# Requesting 6 + 7 (value a + b)
# 6 + 7 = 13