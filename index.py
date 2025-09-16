# Создание и получение объектов модели:
# Добавление данных:
# Для добавления данных применяется метод create():
tom = Person.objects.create(name="Tom", age=23)
# Асинхронная версия метода - acreate:
async def acreate_person():
    person = await Person.objects.acreate(name="Tim", age=26)
    print(person.name)
asyncio.run(acreate_person())
# Для добавления объекта применяется метод save()
tom = Person(name="Tom", age=23)
tom.save()
# Метод bulk_create() позволяет добавить набор объектов, который передается в в метод в качестве параметра:
people = Person.objects.bulk_create([
    Person(name="Kate", age=24),
    Person(name="Ann", age=21),
])
for person in people:
    print(f"{person.id}. {person.name}")

# Получение из бд:
# Метод get() возвращает один объект по определенному условию, которое передается в качестве параметра:
tom = Person.objects.get(name="Tom")    
bob = Person.objects.get(age=23)
# При использовании этого метода надо учитывать, что он предназначен для выборки таких объектов, которые имеются в единичном числе в базе данных.
# Асинхронная версия метода называется aget:
async def get_person():
    person = await Person.objects.aget(id=1)
    print(person.name) 
asyncio.run(get_person())
# Метод get_or_create() возвращает объект, а если его нет в бд, то добавляет в бд новый объект.
bob, created = Person.objects.get_or_create(name="Bob", age=24)
print(created)
print(bob.name)
print(bob.age)
# Если необходимо получить все имеющиеся объекты, то применяется метод all():
people = Person.objects.all()
# Данный метод возвращает объект типа QuerySet.
# Если надо получить все объекты, которые соответствуют определенному критерию, 
# то применяется метод filter(), который в качестве параметра принимает критерий выборки:
people = Person.objects.filter(age=23)
people2 = Person.objects.filter(name="Tom", age=23)
# Метод exclude() позволяют исключить из выборки записи, которые соответвуют переданному в качестве параметра критерию:
people = Person.objects.exclude(age=23)
# Метод in_bulk() (и его асинхронная версия ain_bulk) является более эффективным способом для чтения большого количества записей. 
# В качестве параметра в него можно передать список идентификаторов объектов, которые надо получить. 
# В качестве результата он возвращает словарь, то есть объект dict:
people = Person.objects.in_bulk()
for id in people:
    print(people[id].name)
    print(people[id].age)
people2 = Person.objects.in_bulk([1,3])
for id in people2:
    print(people2[id].name)
    print(people2[id].age)

# Ограничение количества
# С помощью синтаксиса списков можно получить определенную порцию данных из QuerySet:
people = Person.objects.all()[:5]
# В данном случае выбираем первые 5 объектов, что на уровне базы данных транслируется в SQL-выражение LIMIT 5


# Редактирование и удаление объектов модели:
# Обновление:
# Для обновления объекта также применяется метод save():
bob = Person.objects.get(id=2)
bob.name = "Bob"
bob.save()
# В этом случае Django полностью обновляет объект, все его свойства, даже если мы их не изменяли. 
# Чтобы указать, что нам надо обновить только определенные поля, следует использовать параметр update_fields:
bob = Person.objects.get(id=1)
bob.name = "Robert"
bob.save(update_fields=["name"])
# Другой способ обновления объектов представляет метод update() 
#(и его асинхронная версия aupdate()) в сочетании с методом filter, которые вместе выполняют один запрос к базе данных:
number = Person.objects.filter(id=1).update(name="Mike")
# Иногда бывает необходимо изменить значение столбца в бд на основании уже имеющегося значения. В этом случае мы можем использовать функцию F():
Person.objects.all(id=2).update(age = F("age") + 1)
# В данном случае полю age присваивается уже имеющееся значение, увеличенное на единицу.
# Метод update_or_create (и его асинхронная версия aupdate_or_create()) обновляет запись, а если ее нет, то добавляет ее в таблицу:
values_for_update={"name":"Bob", "age": 31}
bob, created = Person.objects.update_or_create(id=2, defaults = values_for_update)
# Метод bulk_update() (и его асинхронная версия abulk_update()) позволяет обновить за один раз набор объектов.
first_person = Person.objects.get(id=1)
first_person.name = "Tomas"
second_person = Person.objects.get(id=2)
second_person.age = 29
number = Person.objects.bulk_update([first_person, second_person], ["name", "age"])
# Для удаления мы можем вызвать метод delete() (либо его асинхронную версию adelete()) у удаляемого объекта:
person = Person.objects.get(id=2)
person.delete()


# Фильтрация:
# Django предоставляет богатые возможности по фильтрации данных. Для фильтрации данных у объекта QuerySet могут применяться следующие методы:
# get(): получает один объект модели
# filter(): получает набор объектов модели, которые соответствуют условию. Результат метода - объект QuerySet
# exclude(): получает набор объектов модели, которые НЕ соответствуют условию. Результат метода - объект QuerySet
# Но кроме обычного равенства свойств модели некоторому значению можно применять и другие условия. 
# Они определяются с помощью спецификатора фильтрации, который указывается в условии после свойства модели через два знака подчеркивания:
# exact выбирает все объекты моделей, в которых свойство равно определенному значению. 
# inexact выполняет ту же самую задачу, только выборка значений не зависит от регистра:
tom = Person.objects.get(name__exact="Tom")
people_by_age = Person.objects.filter(age__exact=32)
tom = Person.objects.get(name__iexact="Tom")
# Если необходимо найти данные, где поле таблицы имеет значение NULL, то свойству модели передается значение None:
people_by_name = Person.objects.filter(name__exact=None)
# contains находит строки, которые содержат некоторую подстроку, причем поиск регистрозависимый. 
# icontains выполняет аналогичную задачу, за тем исключением, что поиск не зависит от регистра:
people1 = Person.objects.filter(name__contains="o")
people2 = Person.objects.filter(name__icontains="T")
# in находит модели со свойством, значение которого равно одному из значений из списка:
people = Person.objects.filter(age__in=[32, 35, 38])
# Ряд спецификаторов позволяют найти объекты, свойства которых больше или меньше определенного значения: 
# gt (больше чем), gte (больше чем или равно), lt (меньше чем), lte (меньше чем или равно):
people = Person.objects.filter(age__lte=32)
people = Person.objects.filter(age__gt=40)
# startswith выбирает объекты моделей со значениями, которые начинаются на определенную строку. Выборка зависит от регистра.
# istartswith выполняет ту же задачу, только выборка не зависит от регистра.
people = Person.objects.filter(name__startswith="To")
people = Person.objects.filter(name__istartswith="To")
# endswith выбирает объекты моделей со значениями, которые заканчиваются на определенную строку. Выборка зависит от регистра.
# iendswith выполняет ту же задачу, только выборка не зависит от регистра.
people = Person.objects.filter(name__endswith="m")
people = Person.objects.filter(name__iendswith="m")
# range определяет диапазон, в которое должно входить значение свойства модели:
people = Person.objects.filter(age__range=(28, 38))
# isnull выбирает объекты моделей, у которых поле в таблице имеет значение NULL (при значении True) или, 
# наоборот, не имеет значение NULL (при значении False)
people = Person.objects.filter(name__isnull=True)
people = Person.objects.filter(age__isnull=False)
# regex и iregex задают регулярное выражение, которому должно соответствовать значение свойства модели. 
# В случае с regex выборка зависит от регистра, а у iregex - не зависит от регистра.
people = Person.objects.filter(name__regex=r"(am|om)$")

# спецификаторы дат:
# Целый ряд спецификаторов фильтрации предназначен для работы с датами:
# date: значение поля должно соответствовать определенной дате. Представляет объект datetime.date
# year: год даты должен соответствовать определенному значению.
# month: определяет месяц даты
# day: определяет день даты
# week: определяет номер недели даты (1-52 или 53)
# week_day: определяет день недели даты (от 1 (воскресенье) до 7 (суббота)
# iso_week_day: определяет день недели даты (от 1 (понедельник) до 7 (воскресенье)
# quarter: определяет номер квартала даты
# time: определяет время даты. Представляет объект datetime.time
# hour: определяет час даты (от 0 до 23)
# minute: определяет минуту даты (от 0 до 59)
# second: определяет секунду даты (от 0 до 59)
if Order.objects.count() == 0:
    Order.objects.create(datetime = datetime(2021, 12, 26, 11, 25, 34))
    Order.objects.create(datetime = datetime(2022, 5, 12, 12, 25, 34))
orders = Order.objects.filter(datetime__month=5)
for order in orders:
    print(order.datetime)
orders = Order.objects.filter(datetime__month__gt=5)
for order in orders:
    print(order.datetime)
# Поиск по дате и времени:
orders = Order.objects.filter(datetime__date=date(2022, 5, 22))
for order in orders:
    print(order.datetime)
orders = Order.objects.filter(datetime__time__gt=time(12, 20, 0))
for order in orders:
    print(order.datetime)

# Логические операторы:
# Оператор AND (&) указывает, что оба условия должны быть истинными:
people = Person.objects.filter(name="Tom") & Person.objects.filter(age=22)
# Оператор OR (|) указывает, что достаточно, чтобы одно из двух условий было истинным:
people = Person.objects.filter(name="Tom") | Person.objects.filter(age=22)
# Оператор XOR (^) указывает, что необходимо, чтобы только одно из двух условий было истинно:
people = Person.objects.filter(name="Tom") ^ Person.objects.filter(age=22)


# Сортировка:
# Для сортировки по возрастанию применяется функция order_by.
people = Person.objects.order_by("name")
for person in people:
    print(person.name)
people = Person.objects.order_by("name", "age")
# Для сортировки по убыванию перед названием поля указывается знак минус:
people = Person.objects.order_by("-name")

# Методы values() и values_list() предназначены для оптимизации: для извлечения поднабора данных без необходимости создания полного объекта модели.
# values возвращает объект QuerySet, где каждый объект модели представлен в виде словаря:
people = Person.objects.values()
print(people)
people = Person.objects.values("id", "name")
print(people)
# Метод values_list во многом аналогичен values(): он возвращает объект QuerySet, который состоит из кортежей. 
# Каждый кортеж хранит данные одного объекта модели.
people = Person.objects.values_list()
print(people)
people = Person.objects.values_list("id", "name")
print(people)
# Если выбирается только одно поле, то в итоге получится набор кортежей, в каждом из которых будет по одному значению. 
# Но передав параметру flat значение True можно упростить набор, вынеся значения на уровень выше:
people = Person.objects.values_list("name", flat=True)
print(people)


# Операции с множествами:
# distinct() выбирает уникальные значения:
people = Person.objects.values_list("name", flat=True).distinct()
print(people)
# Метод union() возвращает QuerySet, который является объединением двух QuerySet, что на уровне базы данных соответствует выполнению оператора UNION:
toms = Person.objects.filter(name="Tom")
bobs = Person.objects.filter(name="Bob")
people = toms.union(bobs)
# По умолчанию метод union() выбирает только уникальные значения из обоих выборок. Если такое поведение нежелательно, то в метод необходимо передать аргумент all=True:
people = toms.values("name").union(bobs, all=True)
print(people)
# Метод intersection() возвращает QuerySet в виде перечения других QuerySet (то есть находит объекты, которые есть во всех выборках).
# На уровне базы данных это будет соответствовать выполнению SQL-оператора INTERSECT:
toms = Person.objects.filter(name="Tom")
less35 = Person.objects.filter(age__lt=35)
people = toms.intersection(less35)
print(people.values())
# Метод difference() возвращает QuerySet в виде разности других QuerySet (то есть находит объекты, которые есть в первой выборке, но отсутствуют в других). 
# На уровне базы данных это будет соответствовать выполнению SQL-оператора EXCEPT:
toms = Person.objects.filter(name="Tom")
less35 = Person.objects.filter(age__lt=35)
people = toms.difference(less35)
print(people.values())


# Получение отдельных объектов и проверка их наличия
# Метод latest() (и его асинхронная версия alatest()) возвращает объект, где были самые последние изменения в определенных полях.
latest_person = Person.objects.latest("id")
print(f"{latest_person.name} - {latest_person.age}")
# Метод earliest() (и его асинхронная версия aearliest()) возвращает объект, где были самые ранние изменения в определенных полях.
earliest_person = Person.objects.earliest("id")
print(f"{earliest_person.name} - {earliest_person.age}")
# Можно передать набор полей:
latest_person = Person.objects.latest("age", "-name")
print(f"{latest_person.name} - {latest_person.age}")
# Если передается поле c минусом, то поиск идет в обратном порядке: для метода latest идет поиск поля с самыми ранними изменениями, 
# а для метода earliest - с самыми поздними изменениями. Если ни одного объекта не найдено (например, в случае с пустым набором), 
# оба метода генерируют исключение DoesNotExist

# Метод first() (и его асинхронная версия afirst()) возвращает первый объект из набора.
first_person = Person.objects.first()
print(f"{first_person.name} - {first_person.age}")
# Метод last() (и его асинхронная версия alast()) возвращает последний объект из набора.
last_person = Person.objects.last()
print(f"{last_person.name} - {last_person.age}")
# Если ни одного объекта не найдено (например, в случае с пустым набором), оба метода возвращают значение None

# Метод exists() (и его асинхронная версия aexists()) возвращает True, если набор QuerySet содержит данные, и False - если не содержит:
is_present = Person.objects.filter(name = "Tom").exists()
# Метод contains() (и его асинхронная версия acontains()) возвращает True, если набор QuerySet содержит определенный объект, и False - если не содержит:
last_person = Person.objects.last()
is_present = Person.objects.filter(age__lt=35).contains(last_person)


# Количество объектов:
# Для вычисления количества объектов у QuerySet применяется метод count() и его асинхронная версия acount():
number = Person.objects.count()
print(number)
# Метод aggregate:
# Агрегатные операции позволяют получить одно скалярное значение, подсчитанное на наборе данных по определенному критерию. 
# Для выполнения агрегатных операций применяется метод aggregate, который принимает один из объектов следующих классов:
# Avg: вычисляет среднее значение
# Min: вычисляет минимальное значение
# Max: вычисляет максимальное значение
# Sum: вычисляет сумму
from django.db.models import Avg, Min, Max, Sum
avg_age = Person.objects.aggregate(Avg("age"))
print(avg_age)
min_age = Person.objects.aggregate(Min("age"))
print(min_age)
max_age = Person.objects.aggregate(Max("age"))
print(max_age)
sum = Person.objects.aggregate(Sum("age"))
print(sum)


# Django автоматически транслирует методы QuerySet в соответствующие SQL-выражения, которые затем выполняются в базе данных. 
# Однако фреймворк также позволяет непосредственно определить SQL-запрос и выполнять его. 
# Для этого применяется метод raw(), в который передается SQL-запрос:
people = Person.objects.raw("SELECT id, name FROM hello_person")

# Передача параметров:
# С помощью параметра params в метод raw() можно передать значения для параметров в SQL-запросе:
name_for_filter = "Tom"
age_for_filter = 35
people = Person.objects.raw("SELECT * FROM hello_person WHERE name = %s OR age > %s", [name_for_filter, age_for_filter])

# Выполнение команд SQL:
# Слабым местом метода raw() является то, что он позволяет выполнять только команду SELECT, 
# которая возвращает набор строк. Если же мы хотим выполнить другие sql-команды: UPDATE, INSERT или DELETE или другие типы SELECT-запросов, 
# то в этом случае мы можем воспользоваться функционалом django.db.connection.
# Объект django.db.connection представляет подключение к базе данных:
from django.db import connection
with connection.cursor() as cursor:
        cursor.execute("UPDATE hello_person SET name ='Tomas' WHERE name='Tom' AND age=22")
        cursor.execute("SELECT * FROM hello_person WHERE name = 'Tomas'")
        row = cursor.fetchone()     
        print(row)


# Отношение один ко многим:
# Рассмотрим организацию связи один ко многим, при которой одна главная сущность может быть связаны с несколькими зависимыми сущностями:
class Company(models.Model):
    name = models.CharField(max_length=30)
class Product(models.Model):
    company = models.ForeignKey(Company, on_delete = models.CASCADE)
    name = models.CharField(max_length=30)
    price = models.IntegerField()
# Конструктор типа models.ForeignKey настраивает связь с главной сущностью. 
# Первый параметр указывает, с какой моделью будет создаваться связь - в данном случае это модель Company. 
# Второй параметр - on_delete задает опцию удаления объекта текущей модели при удалении связанного объекта главной модели. 
# Всего для параметра on_delete мы можем использовать следующие значения:
# models.CASCADE: автоматически удаляет строку из зависимой таблицы, если удаляется связанная строка из главной таблицы
# models.PROTECT: блокирует удаление строки из главной таблицы, если с ней связаны какие-либо строки из зависимой таблицы
# models.SET_NULL: устанавливает NULL при удалении связанной строка из главной таблицы
# models.SET_DEFAULT: устанавливает значение по умолчанию для внешнего ключа в зависимой таблице.
# В этом случае для этого столбца должно быть задано значение по умолчанию
# models.DO_NOTHING: при удалении связанной строки из главной таблицы не производится никаких действий в зависимой таблице

# Операции с моделями:
# Из определения таблиц мы видим, что модель Product связана с таблицей Company через столбец "company_id". 
# Однако в самом определении модели Product есть поле company, через которое можно получить связанную сущность:
Product.objects.get(id=1).company.id
# получение названия связанной с товаром компании
Product.objects.get(id=1).company.name
# получение товаров, которые принадлежат к компании "Apple"
Product.objects.filter(company__name="Apple")
# С помощью выражения модель__свойство (два подчеркивания) можно использовать свойство главной модели для фильтрации по объектам зависимой модели.
# Хотя с точки зрения модели Company она не имеет никаких свойств, которые связывали бы ее с моделью Product. Но с помощью синтаксиса:
# "главная_модель"."зависимая_модель"_set можно изменить направление связи.
apple = Company.objects.get(name="Apple")
# получение всех товаров
apple.product_set.all()
# получение количества товаров
apple.product_set.count()
# получение товаров, название которых начинается на "iPhone"
apple.product_set.filter(name__startwith="iPhone")
# Причем с помощью выражения _set можно выполнять операции добавления, изменения, удаления объектов зависимой модели из главной модели:
apple = Company.objects.create(name="Apple")
# создание товара определенной компании
apple.product_set.create(name="iPhone 8", price=67890)
# отдельное создание объекта с последующим добавлением
ipad = Product(name="iPad", price=34560)
# при добавлении необходимо указать параметр bulk =False
apple.product_set.add(ipad, bulk =False)
apple.product_set.clear()
# исключает из компании все товары, 
# при этом товары остаются в бд, просто им не назначена компания
# работает, если в зависимой модели ForeignKey(Company, null = True)
ipad = Product.objects.get(name="iPad")
apple.product_set.remove(ipad)
# то же самое, только в отношении одного объекта
# Стоит отметить три метода:

# add(): добавляет связь между объектом зависимой модели и объектом главной модели.
# В своей сути этот метод фактически вызывает для модели метод update() для добавления связи. 
# Однако это требует, чтобы обе модели уже были в базе данных. И чтобы обойти это ограничение, применяется параметр bulk=False, 
# для того, чтобы объект зависимой модели сразу был добавлен и для него была установлена связь.

# clear(): удаляет связь между всеми объектами зависимой модели и объектом главной модели. 
# При этом сами объекты зависимой модели остаются в базе данных, и для их внешнего ключа устанавливается значение NULL.
# Поэтому данный метод будет работать, если в самой зависимой модели при установки связи использовался параметр null=True:
# ForeignKey(Company, null = True).

# remove(): также, как и clear() удаляет связь, только между одним объектом зависимой модели и объектом главной модели.
# При этом также все объекты остаются в бд. И также в самой зависимой модели при установки связи должен использоваться параметр null=True


# # Отношение многие ко многим:
# Связь многие ко многим описывает ситуацию, когда объект первой модели может одновременно ассоциироваться с несколькими объектами второй модели. 
# И наоборот, один объект второй модели может также одновременно быть ассоциирован с несколькими объектами первой модели.
class Course(models.Model):
    name = models.CharField(max_length=30)
class Student(models.Model):
    name = models.CharField(max_length=30)
    courses = models.ManyToManyField(Course)
# В конструктор models.ManyToManyField передается сущность, с которой устанавливается отношение многие ко многим. 
# В результате будет создаваться промежуточная таблица, через которую собственно и будет осуществляться связь.
# В данном случае "hello_student_courses" выступает в качестве связующей таблицы. 
# Она называется по шаблону имя_таблицы + имя_связующего_поля_из_таблицы.

# Операции с моделями:
# Через свойство courses в модели Student мы можем получать связанные со студентом курсы и управлять ими.
tom = Student.objects.create(name="Tom")
tom.courses.create(name="Algebra")
courses = Student.objects.get(name="Tom").courses.all()
students = Student.objects.filter(courses__name="Algebra")
# Для передачи в метод filter названия курса используется параметр, название которого начинается с названия свойства, 
# через которое идет связь со второй моделью. И далее через два знака подчеркивания указывается имя свойства второй модели, 
# например, courses__name или courses__id.
# Однако что если мы хотим получить информацию о студентах по определенному курсу? В этом случае нам надо использовать синтаксис _set.
python = Course.objects.create(name="Python")
python.student_set.create(name="Bob")
sam = Student(name="Sam")
sam.save()
python.student_set.add(sam)
students = python.student_set.all()
number = python.student_set.count()
python.student_set.remove(sam)
python.student_set.clear()

# Определение промежуточной сущности:
# Если нам надо в промежуточной таблице хранить еще какие-либо данные, можно создать промежуточную модель вручную, 
# она будет хранить все дополнительные атрибуты (например, оценку студента по курсу, дату зачисления), 
# а также будет связана отношением один ко многим с обеими моделями.
class Course(models.Model):
    name = models.CharField(max_length=30)
class Student(models.Model):
    name = models.CharField(max_length=30)
    courses = models.ManyToManyField(Course, through="Enrollment")
class Enrollment(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    date = models.DateField() 
    mark = models.IntegerField(max_value=5)  
# Модели Student и Course остаются связанными отношением многие-ко-многим, однако теперь мы явно определяем промежуточную модель - Enrollment, 
# которая связана отношением один-ко-многим с обеими моделями и при этом также определяет два дополнительных поля. 
# Для связи с промежуточной моделью в конструктор ForeignKey передается параметр through, 
# который указывает на название промежуточной таблицы, создаваемой для промежуточной модели
python = Course.objects.create(name="Python")
tom = Student.objects.create(name="Tom")
sam = Student.objects.create(name="Sam")
tom_python = Enrollment(student = tom, course= python,
                        date=date.today(), mark = 5)
sam_python = Enrollment(student = sam, course= python,
                        date=date.today(), mark = 4)
tom_python.save()
sam_python.save()
students = Student.objects.filter(
    courses__name="Python",
    enrollment__mark__lte=4)


# Отношение один к одному:
# Отношение один к одному предполагает, что одна строка из одной таблицы может быть связана только с одной сущностью из другой таблицы. 
# Например, пользователь может иметь какие-либо данные, которые описывают его учетные данные. 
# Всю базовую информацию о пользователе, типа имени, возраста, можно выделить в одну модель, 
# а учетные данные - логин, пароль, время последнего входа в систему, количество неудачных входов и т.д. - в другую модель:
class User(models.Model):
    name = models.CharField(max_length=20)
class Account(models.Model):
    login = models.CharField(max_length=20)
    password = models.CharField(max_length=20)
    user = models.OneToOneField(User, on_delete = models.CASCADE, primary_key = True)
# Для создания этого отношения один к одному применяется конструктор типа models.OneToOneField(). 
# Его первый параметр указывает, с какой моделью будет ассоциирована данная сущность (в данном случае ассоциация с моделью User). 
# Второй параметр on_delete = models.CASCADE говорит, что данные текущей модели (Account) 
# будут удаляться в случае удаления связанного объекта главной модели (User). Третий параметр primary_key = True указывает, 
# что внешний ключ (через который идет связь с главной моделью) в то же время будет выступать и в качестве первичного ключа. 
# И соответственно создавать отдельное поле для первичного ключа не надо.

# Операции с моделями:
# С помощью свойства user в модели Account мы можем манипулировать связанным объектом модели User:
sam = User.objects.create(name="Sam")
acc = Account.objects.create(login = "1234", password="6565", user=sam)
acc.user.name = "Bob"
acc.user.save()
# Однако через модель User мы также можем оказывать влияние на связанный объект Account.
# Несмотря на то, что явным образом в модели User определено только одно свойство - name, 
# при связи один к одному неявно создается еще одно свойство, которое называется по имени зависимой модели 
# и которое указывает на связанный объект этой модели.
# То есть в данном случае это свойство будет называться "account":
tom = User.objects.create(name="Tom")
acc = Account(login = "1234", password="6565")
tom.account = acc
tom.account.save()
tom.account.login = "qwerty"
tom.account.password = "123456"
tom.account.save()
# Подобным образом можно выполнять фильтрацию по обоим моделям и их свойствам:
tom = User.objects.get(name="Tom")
tom_acc = Account.objects.get(user=tom)
print(f"login: {tom_acc.login}, password: {tom_acc.password}")
bob_acc = Account.objects.get(user__name="Bob")
print(f"login: {bob_acc.login}, password: {bob_acc.password}")
user = User.objects.get(account__login="qwerty")
print(user.name)