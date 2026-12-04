prior = 0.2
joint_hot=prior*0.9
joint_cool=(1-prior)*0.1
print(round(joint_hot/(joint_hot+joint_cool),3))
