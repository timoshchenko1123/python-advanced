from re import U
import factory
from factory import fuzzy


class UserFactory(factory.Factory):
    class Meta:
        model = dict

    name = factory.Faker("first_name")
    age = factory.Faker("pyint", min_value=18, max_value=100)
    nickname = factory.LazyAttribute(lambda obj: obj.name.lower())


user = UserFactory()
user1 = UserFactory()
user_build = UserFactory.build()

print(user)
print(user)
print(user1)
print(user1)
print(user_build)
print(user_build)
