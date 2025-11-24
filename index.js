// let i=3;
// while(i<=5){
//     console.log(i);
//     i++;
// }
// let i=0;
// do{
//     console.log(i);
//     i++;
// }
// while(i<=5);
// let str="Parashuram";
// for(let i of str){
//     console.log("i=",i);
// }
// let str="Parashuram";
// let size=0;
// for(let i of str){
//     console.log("i=",i);
//     size++;
// }
// console.log("string size=",size);
// 
// for(let num=0; num<=100; num++){
//     if(num%2===0){
//         console.log("num=",num);
//     }
// } 
// let gamenum=25;
// let usernum=prompt("Guess the game number:");
// while(usernum != gamenum){
//     usernum=prompt("You entered wrong number,Guess again.");
// }
// console.log("congratultion you entered the right number.")
// str="ram";
// str2="parashuram";
// console.log(str);
// console.log(str2.length);
// console.log(str[2]);
// console.log(str[0]);
// let specialstring=`this is template literals ${1+2+3}`;
// console.log(specialstring);
// console.log(typeof specialstring);
// let obj={
//     item:"pen",
//     price:10,
// };
// let output=`the cost of ${obj.item} is ${obj.price} rupees.`;
// console.log(output);
// //or
// console.log("the cost of" ,obj.item,"is",obj.price,"rupees.");
// console.log("Apna \nCollege");//escape character.
// console.log("Apna\tCollege");//tab space.
// let str="apna\ncollege";
// console.log(str.length);
// let str="Parashuram";
// console.log(str);
// console.log(str.toUpperCase());
// let str="PARASHURAM";
// console.log(str);
// console.log(str.toLowerCase());
// let str = "     Apna college  JS       ";
// console.log(str.trim());
// let str="parashuram";
// console.log(str.slice(7,10));
// let str1="Parashu";
// let str2="ram.";
// console.log(str1.concat(str2));
// //or
// res="I am "+str1+str2;
// console.log(res);
// let str="hello";
// console.log(str.replace("lo","p"));
// let str="hellololo";
// console.log(str.replaceAll("lo","p"));
// let str="Ram";
// console.log(str.charAt(0));
// let fullname=prompt("enter your name without spaces.");
// console.log(fullname);
// let username="@"+fullname+fullname.length;
// console.log(username);
// let marks=[87,78,98,56,95];
// console.log(marks);
// let heroes =["ironman","thor","hulk","shaktiman","spiderman"];
// console.log(heroes);
// let marks=[87,78,98,56,95];
// console.log(marks[2]);
// let heroes =["ironman","thor","hulk","shaktiman","spiderman"];
// console.log(heroes[2]);
// let heroes =["ironman","thor","hulk","shaktiman","spiderman","antman"];
// for(let idx=0; idx<heroes.length; idx++){
//     console.log(heroes[idx]);
// }
// let cities=["delhi","pune","mumbai","hyderabad","gurgaon"];
// for(let city of cities){
//     console.log(city);
// }
// let marks=[85,97,44,37,76,60];
// let sum=0;
// for(let vel of marks){
//     sum += vel;
//     //console.log(vel);
// }
// let avg = sum / marks.length;
// console.log(`avg marks of the class = ${avg}`);
//let items=[250,645,300,900,50];
// let i=0;
// for(let val of items){
//     let offer = val/10;
//     items[i] -= offer;
//     console.log(`value after offer=${items[i]}`);
//     i++;
// }
// console.log(items); 
// for(let i=0; i<items.length; i++){
//     let offer=items[i]/10;
//     items[i]-=offer;
// }
// console.log(items);
// let fooditems=["potato","apple","litchi","tomato"];
// console.log(fooditems.push("chips","burger","paneer"));
// console.log(fooditems);
// let fooditems=["potato","apple","litchi","tomato"];
// console.log(fooditems);
// fooditems.pop();
// console.log(fooditems);
// let fooditems=["potato","apple","litchi","tomato"];
// console.log(fooditems);
// console.log(fooditems.toString());
// let marvelheroes=["thor","spiderman","ironman"];
// let dcheroes=["superman","batman"];
// let indianheroes=["shaktiman","krish"];
// let heroes=marvelheroes.concat(dcheroes,indianheroes);
// console.log(heroes);
// let marvelheroes=["thor","spiderman","ironman"];
// marvelheroes.unshift("antman");
// console.log(marvelheroes);
// let marvelheroes=["thor","spiderman","ironman"];
// let val=marvelheroes.shift();
// console.log("which is shift :",val);
// console.log(marvelheroes);
// console.log("deleted",val);
// let marvelheroes=["thor","spiderman","ironman","antman","dr.strange"];
// console.log(marvelheroes);
// console.log(marvelheroes.slice(1,4));
// let arr=[1,2,3,4,5,6,7];
// arr.splice(2,2,101,102);
// console.log(arr);
// let arr=[1,2,4,5,6,7];
// arr.splice(2,0,3);
// console.log(arr);
// let arr=[1,1,2,3,4,5];
// arr.splice(0,1);
// console.log(arr);
// let arr=[1,2,2,4,5,6,7];
// arr.splice(2,1,3);
// console.log(arr);
// let companies=["bloomberg","microsoft","uber","google","ibm","netflix"];
// console.log(companies);
// companies.shift();
// console.log(companies);
// companies.splice(1,1,"ola");
// console.log(companies);
// let companies=["bloomberg","microsoft","uber","google","ibm","netflix"];
// console.log(companies);
// companies.splice(2,1,"ola");
// console.log(companies);
// 
// function myfunction(){
//     console.log("Wel come to Apna College!");
//     console.log("We are lerning JS :)");
// }
// myfunction();
// myfunction();
// function myfunction(msg,n){
//     console.log(msg,n);
// }
// myfunction("I Love JS",100);
// function sum(x,y){
//     s=x+y;
//     return s;
// }
// let val = sum(3,4);
// console.log(val);
// function sum(a,b)=>{
//     return a+b;
// }
// const arrowsum=(a,b)=>{
//      return a+b;
// }
// console.log(arrowsum(3,4));
// const arrowmul=(a,b)=>{
//      return a*b;
// }
// console.log(arrowmul(3,4));
// const printHello=()=>{
//    return "hello";
// };
//console.log(printHello());
// function countvowels(str) {
//     let count = 0;
//     for (const char of str) {
//         if (char === "a" || char === "e" || char === "i" || char === "o" || char === "u")
//         count++;
//     }
//     return count;
//    console.log(count);
// }
// console.log(countvowels("apnacollege")); 
// let arr=["apnacollege"];
// arr.forEach(countvowels=(str)=>{
//     let count=0;
//     for(const char of str){
//         if( char === "a" || char === "e" || char === "i"|| char ==="o" || char === "u" ){
//             count++;
//         }
//         console.log(char);
//         // return str;
//     }
//     return count;
// });
// console.log(countvowels("apnacollege")); 
// let arr=[1, 2, 3, 4, 5];
// console.log(arr);
// arr.forEach(function printval(val){
//     console.log(val);
// });
// let arr=["pune","delhi","mumbai"];
// console.log(arr);
// arr.forEach((val)=>{
//     console.log(val.toUpperCase());
// });
// let nums=[2, 3, 4, 5, 6];
// nums.forEach((num)=>{
//     console.log(num*num);
// });
// let nums=[2, 3, 4, 5, 6];
// let calcsquare=(num)=>{
//     console.log(`Square of ${num} = ${num*num}`);
// }
// nums.forEach(calcsquare);
// let nums =[5, 6, 7, 8];
// let newArr=nums.map((val)=>{
//     return val*2;
// });
// console.log(newArr);
// let num=[2, 3, 4, 5, 6, 7, 8];
// let nerArr=num.filter((val)=>{
//     return val%2===0;
// });
// console.log(nerArr);
// let arr=[1,2,3,4];
// const output=arr.reduce((res,curr)=>{
//     return res+curr;
// });
// console.log(output);
// let arr=[5,6, 101, 1, 2];
// const output=arr.reduce((prev,curr)=>{
//     return prev>curr ? prev : curr;
// });
// console.log(output);
// let marks=[99, 94,45,98,35];
// let toppers=marks.filter((val)=>{
//     return val>90;
// });
// console.log(toppers);
let n=prompt("enter a number");
let arr=[];
for(let i=1; i<=n; i++){
    arr[i-1]=i;
};
console.log(arr);
let sum=arr.reduce((prev,curr)=>{
    return prev+curr;
});
console.log(`sum = ${sum}`);
let factorial=arr.reduce((prev,curr)=>{
    return prev*curr;
});
console.log(`Product = ${factorial}`);