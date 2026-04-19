import tensorflow.compat.v1 as tf
import os

# M1 맥북에서 불필요한 로그를 줄여줍니다
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'

# 2.x 환경에서 1.x 코드를 쓰기 위한 필수 설정
tf.disable_v2_behavior()

node1 = tf.placeholder(tf.float32)
node2 = tf.placeholder(tf.float32)
adder_node = node1 + node2

sess = tf.Session()
print("결과 값:", sess.run(adder_node, feed_dict={node1: 3, node2: 4.5}))