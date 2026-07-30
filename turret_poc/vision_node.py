import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Point
import cv2
import numpy as np

class VisionNode(Node):
    def __init__(self):
        super().__init__('vision_node')
        self.publisher_ = self.create_publisher(Point, 'target_coordinates', 10)
        
        # CHANGED: 0.01 forces the script to pull frames as fast as your webcam allows (no more lag)
        self.timer = self.create_timer(0.01, self.timer_callback) 
        self.cap = cv2.VideoCapture(0)
        
        if not self.cap.isOpened():
            self.get_logger().error("Cannot open webcam!")

    def timer_callback(self):
        ret, frame = self.cap.read()
        if not ret:
            return

        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        
        # New HSV values for Purple
        # (In OpenCV, Hue for purple/violet falls roughly between 125 and 160)
        lower_purple = np.array([125, 50, 50])
        upper_purple = np.array([160, 255, 255])
        
        mask = cv2.inRange(hsv, lower_purple, upper_purple)
        
        contours, _ = cv2.findContours(mask, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
        
        if contours:
            largest_contour = max(contours, key=cv2.contourArea)
            
            # Increased threshold to 4000 to ignore small purple background noise
            # and only lock onto the larger disk pad.
            if cv2.contourArea(largest_contour) > 4000: 
                M = cv2.moments(largest_contour)
                if M["m00"] != 0:
                    cx = int(M["m10"] / M["m00"])
                    cy = int(M["m01"] / M["m00"])
                    
                    msg = Point()
                    msg.x = float(cx)
                    msg.y = float(cy)
                    msg.z = 0.0
                    self.publisher_.publish(msg)
                    
                    cv2.drawMarker(frame, (cx, cy), (0, 0, 255), cv2.MARKER_CROSS, 20, 2)
        
        # Display both windows
        cv2.imshow('Vision Tracker', frame)
        cv2.imshow('HSV Mask', mask)
        cv2.waitKey(1)

    def destroy_node(self):
        self.cap.release()
        cv2.destroyAllWindows()
        super().destroy_node()

def main(args=None):
    rclpy.init(args=args)
    node = VisionNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()






# import rclpy
# from rclpy.node import Node
# import cv2
# import numpy as np
# from geometry_msgs.msg import Point



# class VisionNode(Node):
#     def __init__(self):
#         super().__init__('vision_node')
#         self.cap = cv2.VideoCapture(0)
#         timer_period = 0.1
#         self.timer =self.create_timer(timer_period, self.timer_callback)
#         self.target_pub = self.create_publisher(Point, 'target_coordinates', 10)

#     def timer_callback(self):
#         success, frame = self.cap.read()        

#         if success:
#             frame_hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
#             lower_yellow = np.array([25, 70, 70])
#             upper_yellow = np.array([50, 255, 255])

#             mask = cv2.inRange(frame_hsv, lower_yellow, upper_yellow)

#         # 1. Find the outlines of all the white blobs in the mask
#             contours, _ = cv2.findContours(mask, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

#             if contours:
#                 # 2. Pick the largest blob (assuming it's the tennis ball)
#                 largest_contour = max(contours, key=cv2.contourArea)
                
#                 # 3. Calculate the mathematical center of that blob
#                 M = cv2.moments(largest_contour)
#                 if M["m00"] > 0:
#                     cx = int(M["m10"] / M["m00"])
#                     cy = int(M["m01"] / M["m00"])
                    
#                     # 4. Draw a red crosshair directly on the original BGR frame
#                     cv2.circle(frame, (cx, cy), 5, (0, 0, 255), -1)
                    
#                     # Log the coordinates to the terminal so we can verify it works
#                     self.get_logger().info(f"Target locked at X: {cx}, Y: {cy}")    

#             cv2.imshow("turrer vision PoC", frame)
#             cv2.imshow("mask window", mask)
#             cv2.waitKey(1)
        
#         else:
#             # Create the message
#                     msg = Point()
#                     msg.x = float(cx)
#                     msg.y = float(cy)
#                     msg.z = 0.0
                    
#                     # Publish the message to the network
#                     self.target_pub.publish(msg)




         


# def main(args=None):
#     # 1. The Network Boot-up
#     rclpy.init(args=args)
    
#     # 2. The Setup
#     node = VisionNode()
    
#     # 3. The Heartbeat (Wrapped in a try/except to catch Ctrl+C gracefully)
#     try:
#         rclpy.spin(node)
#     except KeyboardInterrupt:
#         pass  # Do nothing special on Ctrl+C, just break the spin loop
        
#     # 4. The Clean Exit
#     finally:
#         node.destroy_node()
#         rclpy.shutdown()

# # 5. The Front Door
# if __name__ == '__main__':
#     main()