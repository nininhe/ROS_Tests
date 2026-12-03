#!/usr/bin/env python
# license removed for brevity
import rospy
from std_msgs.msg import Int16 # msg type (another msg types can be show in ros with rosmsgs show info)

def talker():
                        #name of the topic and msg type
    pub = rospy.Publisher('number_output', Int16, queue_size=10) # 10 msgs on the queue
    rospy.init_node('int_publisher', anonymous=False) # anonymous gives random numbers to certificate that the node name is unique
    rate = rospy.Rate(10) # 10 msgs per second 
    while not rospy.is_shutdown(): # (Ctrl + C)
        num_msg = 14 # value of the num_msg
        pub.publish(num_msg) # print, cout
        rate.sleep()

if __name__ == '__main__':
    try:
        talker()
    except rospy.ROSInterruptException:
        pass