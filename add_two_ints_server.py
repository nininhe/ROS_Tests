#!/usr/bin/env python3

from __future__ import print_function 

from beginner_tutorials.srv import AddTwoInts,AddTwoIntsResponse # these srv files were made in a previous tutorial about services.
import rospy

def handle_add_two_ints(req): # makes a function that will print the values that will be returned (line 9) and sum the first with the second value (line 10)
    print("Returning [%s + %s = %s]"%(req.a, req.b, (req.a + req.b)))
    return AddTwoIntsResponse(req.a + req.b) 

def add_two_ints_server():
    rospy.init_node('add_two_ints_server') # we use init_node to declare our node (in this case, our node is 'add_two_ints_server')
    s = rospy.Service('add_two_ints', AddTwoInts, handle_add_two_ints) # add_two_ints is the name of the service we're setting.
    # the AddTwoIntsReponse is included in the function handle_add_two_ints
    print("Ready to add two ints.") 
    rospy.spin() # this function makes the operation stop when commanded (^C)

if __name__ == "__main__":
    add_two_ints_server()

# at ROS, when you run "rosrun pkg_name add_two_ints_server.py" in the terminal, you must receive the information:
# Ready to receive two ints.
# when these ints are received by the add_two_ints_client.py service, it'll appear:
# Returning [a + b = sum]