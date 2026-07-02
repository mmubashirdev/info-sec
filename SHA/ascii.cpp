#include<iostream>
using namespace std;
int main(){
  // One way 
  char letter = 'A'; // Character
  int ascii = static_cast<int>(letter); // typecasting
  cout<<letter<<" ==> "<<ascii<<endl; 

  // Another way 
  char letter1 = 'a';
  int ascii1 = int(letter1);
  cout<<letter1<<" ==> "<<ascii1<<endl;
  return 0;
}