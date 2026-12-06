#!/usr/bin/env python3
import rospy
from geometry_msgs.msg import Twist 
from turtlesim.msg import Pose # earn by rostopic list while running turtlesim.

class vel_manipulator:

    def __init__(self):
        pub_topic_name="/turtle1/cmd_vel" # variable value
        sub_topic_name="/turtle1/pose" # variable value

        self.pub = rospy.Publisher(pub_topic_name, Twist, queue_size=10)
        self.number_subscriber = rospy.Subscriber(sub_topic_name, Pose, self.pose_callback) # rostopic echo /turtle1/pose show the coordinates of the turtle
        self.velocity_msg = Twist()

    def pose_callback(self, msg): # to know what msg /turtle1/pose is giving, try rosmsg info /turtle1/Pose, itll give a bunch of float values in each xyz value
        # we're using x and y values to LINEAR and only z to ANGULAR values.
        if (msg.x >= 7): 
            ## STOPPING CONDITION
            self.velocity_msg.linear.x = 0
        else:
            self.velocity_msg.linear.x = 0.5

        self.pub.publish(self.velocity_msg)

if __name__ == '__main__':
    node_name = "TurtleSim Saver"
    rospy.init_node(node_name)
    vel_manipulator()
    rospy.spin()

# i made some mistakes in the very first try of loading this topic.
# first, i mispelled the self.pub = rospy.Publisher in line 12 (i wrote rospy.Publish)
# secondly, the right way to set a queue is QUEUE_SIZE instead of jus "queue".