#!/usr/bin/env python
import rospy
from std_msgs.msg import Int16

def num_callback(data): # rosmsg info std_msgs/Int16
    # print("Direct: ", data, " / ", "Sub Objects: ", data.data)
    # MANIPULATE DATA
    number = data.data #data.data is our date value. in the publisher, data is equal to 14.
    number += 10 # we can manipulate the data by adding random numbers at the variable that contains the data original value (it doesnt change)
    print(number)

def listener():

    # In ROS, nodes are uniquely named. If two nodes with the same
    # name are launched, the previous one is kicked off. The
    # anonymous=True flag means that rospy will choose a unique
    # name for our 'listener' node so that multiple listeners can
    # run simultaneously.
    rospy.init_node('int_subscriber', anonymous=False)

                # name of the topic and msg type
    rospy.Subscriber("number_output", Int16, num_callback)

    # spin() simply keeps python from exiting until this node is stopped
    rospy.spin()

if __name__ == '__main__':
    listener()