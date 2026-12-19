const arr1 = []
arr1.push(1)
arr1.push(11)
arr1.push(111)
arr1.push(1111)

arr1[5] = 111111

console.log(arr1)

//for (let i = 0; i < arr1.length; i++) {
//   console.log(arr1[i])
// }

for (let e of arr1) {
  console.log(e)
}
