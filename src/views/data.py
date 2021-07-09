from utils.singleton import Singleton

users = [
    {
        'login': 'john',
        'password': 'john123',
        'nickname': 'John'
    }
]

tasks = [
    {
        'id': 1,
        'title': u'Buy groceries',
        'description': u'Milk, Cheese, Pizza, Fruit, Tylenol',
        'done': True
    },
    {
        'id': 2,
        'title': u'Learn Python',
        'description': u'Need to find a good Python tutorial on the web',
        'done': False
    },
    {
        'id': 3,
        'title': u'Learn Flask',
        'description': u'Need to learn how to build a login authentication',
        'done': False
    }
]


@Singleton
class Data:
    def __init__(self):
        self.data = dict()

    def get_data(self):
        return self.data

    def set_data(self, data):
        self.data = data
