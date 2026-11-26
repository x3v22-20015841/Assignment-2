import uuid

#Generate 2452 UUID random IDs
res = [str(uuid.uuid4()) for _ in range(2452)]
print(res)