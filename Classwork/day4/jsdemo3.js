function Person(name="",age=0)
{
    this.name = name
    this.age = age
}

const p1 = new Person()
console.log(p1)

const p2 = new Person("Asiya",20)
console.log(p2)

const p3 = new Person("Shravani",12)
p3.mobile="9856234523"
console.log(p3)

const p4 = new Person("Prachi",23)
p4.city = "Sangli"
console.log(p4)