import message_pb2

data = message_pb2.Data()
data.id = 0
data.x = 3
data.y = 4
data.z = 5

print(data)

string: bytes = data.SerializeToString()
print(string)

final_data = message_pb2.Data()
final_data.ParseFromString(string)
print(final_data)
