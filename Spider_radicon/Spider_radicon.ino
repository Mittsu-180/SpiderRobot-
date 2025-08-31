//  --------                 --------
// |  D9    |               |  D7    |
// | joint9 |               | joint7 |
//  ----- --------     --------- -----
//       |  D8    |   |  D6    |
//       | joint8 |   | joint6 |
//        --------     --------
//       |  D2    |  |   D4    |
//       | joint2 |  |  joint4 |
//  ----- --------    --------- -----
// |  D3    |               |  D5    |
// | joint3 |               | joint5 |
//  --------                 --------
//                Front

#include <Servo.h>

//サーボ宣言
Servo joint2; //右前ヒップ
Servo joint3; //右前レッグ
Servo joint4; //左前ヒップ
Servo joint5; //左前レッグ
Servo joint6; //左後ヒップ
Servo joint7; //左後レッグ
Servo joint8; //右後ヒップ
Servo joint9; //右後レッグ
Servo neck_servo; //ネックサーボ
const int trigPin = 12;
const int echoPin = 13;
int neck_angle = 90; // ネック初期位置


// ホームポジション
int home_joint2 = 120;
int home_joint3 = 15;
int home_joint4 = 60;
int home_joint5 = 165;
int home_joint6 = 100;
int home_joint7 = 15;
int home_joint8 = 70;
int home_joint9 = 165;

char currentCommand = ' '; // 空白：何も実行しない状態
bool isOneShotDone = false;

void setup() {
  Serial.begin(9600);
  neck_servo.attach(10);
  joint2.attach(2);
  joint3.attach(3);
  joint4.attach(4);
  joint5.attach(5);
  joint6.attach(6);
  joint7.attach(7);
  joint8.attach(8);
  joint9.attach(9);
  pinMode(trigPin, OUTPUT);
  pinMode(echoPin, INPUT);


}


void loop() {
  // コマンドの受信
  if (Serial.available()) {
    String input = Serial.readStringUntil('\n');
    input.trim();

    if (input.startsWith("ANGLE:")) {
      handleRadarCommand(input);  // レーダー命令処理
      return;  // これ以上処理せず戻る
    } else if (input.length() == 1) {
      char command = input.charAt(0);
      Serial.print("受信: ");
      Serial.println(command);

      if (command != currentCommand) {
        currentCommand = command;
        isOneShotDone = false;
      }
    }
  }

  // ✴️ 停止処理
  if (currentCommand == 'S') {
    isOneShotDone = true;
    return;
  }

  // 複数回動作させたいもの
  if (currentCommand == 'F') forward();
  else if (currentCommand == 'B') backward();
  else if (currentCommand == 'L') leftturn();
  else if (currentCommand == 'R') rightturn();
  else if (currentCommand == 'N') neck_leftrotate();
  else if (currentCommand == 'M') neck_rightrotate();
  else if (currentCommand == 'A') standhome();
  else if (currentCommand == 'C') sithome();

  // 一度だけ実行したいコマンド
  else if (currentCommand == 'G' && !isOneShotDone) {
    stand1();
    isOneShotDone = true;
  } else if (currentCommand == 'H' && !isOneShotDone) {
    stand2();
    isOneShotDone = true;
  } else if (currentCommand == 'I' && !isOneShotDone) {
    stand3();
    isOneShotDone = true;
  } else if (currentCommand == 'J' && !isOneShotDone) {
    twist();
    isOneShotDone = true;
  } else if (currentCommand == 'E' && !isOneShotDone) {
    wink();
    isOneShotDone = true;
  } else if (currentCommand == 'D' && !isOneShotDone) {
    downaction();
    isOneShotDone = true;
  }
}


void handleRadarCommand(String input) {
  // 例: "ANGLE:90"
  int angle = input.substring(6).toInt();  // "ANGLE:" は6文字
  angle = constrain(angle, 0, 180);
  neck_servo.write(angle);
  delay(100);

  long duration, distance;
  digitalWrite(trigPin, LOW);
  delayMicroseconds(2);
  digitalWrite(trigPin, HIGH);
  delayMicroseconds(10);
  digitalWrite(trigPin, LOW);

  duration = pulseIn(echoPin, HIGH, 30000);
  distance = duration * 0.034 / 2;

  Serial.print("A:");
  Serial.print(angle);
  Serial.print(",D:");
  Serial.println(distance);
}




// 前進
void forward(){
  joint3.write(home_joint3 + 30);
  joint7.write(home_joint7 + 30);
  delay(100);
  joint2.write(home_joint2 + 30);
  joint8.write(home_joint8 - 30);
  joint4.write(home_joint4);
  joint6.write(home_joint6);
  delay(100);
  joint3.write(home_joint3);
  joint7.write(home_joint7);

  joint5.write(home_joint5 - 30);
  joint9.write(home_joint9 - 30);
  delay(100);
  joint2.write(home_joint2);
  joint8.write(home_joint8);
  joint4.write(home_joint4 - 30);
  joint6.write(home_joint6 + 30);
  delay(100);
  joint5.write(home_joint5);
  joint9.write(home_joint9);
}

// 後退
void backward(){
  joint3.write(home_joint3 + 30);
  joint7.write(home_joint7 + 30);
  delay(100);
  joint2.write(home_joint2);
  joint8.write(home_joint8);
  joint4.write(home_joint4 - 30);
  joint6.write(home_joint6 + 30);
  delay(100);
  joint3.write(home_joint3);
  joint7.write(home_joint7);

  joint5.write(home_joint5 - 30);
  joint9.write(home_joint9 - 30);
  delay(100);
  joint2.write(home_joint2 + 30);
  joint8.write(home_joint8 - 30);
  joint4.write(home_joint4);
  joint6.write(home_joint6);
  delay(100);
  joint5.write(home_joint5);
  joint9.write(home_joint9);
}

// 右旋回
void rightturn(){
  joint5.write(home_joint5 - 30);
  joint9.write(home_joint9 - 30);
  delay(100);
  joint2.write(home_joint2 + 30);
  joint8.write(home_joint8 - 30);
  joint4.write(home_joint4 - 30);
  joint6.write(home_joint6 + 30);
  delay(100);
  joint5.write(home_joint5);
  joint9.write(home_joint9);
  
  joint3.write(home_joint3 + 30);
  joint7.write(home_joint7 + 30);
  delay(100);
  joint2.write(home_joint2);
  joint8.write(home_joint8);
  joint4.write(home_joint4);
  joint6.write(home_joint6);
  delay(100);
  joint3.write(home_joint3);
  joint7.write(home_joint7);
}

// 左旋回
void leftturn(){
  joint3.write(home_joint3 + 30);
  joint7.write(home_joint7 + 30);
  delay(100);
  joint2.write(home_joint2 + 30);
  joint8.write(home_joint8 - 30);
  joint4.write(home_joint4 - 30);
  joint6.write(home_joint6 + 30);
  delay(100);
  joint3.write(home_joint3);
  joint7.write(home_joint7);

  joint5.write(home_joint5 - 30);
  joint9.write(home_joint9 - 30);
  delay(100);
  joint2.write(home_joint2);
  joint8.write(home_joint8);
  joint4.write(home_joint4);
  joint6.write(home_joint6);
  delay(100);
  joint5.write(home_joint5);
  joint9.write(home_joint9);
}


// 首を左に回す
void neck_leftrotate(){
  if (neck_angle < 150){
    neck_angle += 5;
    neck_servo.write(neck_angle);
    delay(5);
  }
}

//首を右に回す
void neck_rightrotate(){
  if (neck_angle > 30) {
    neck_angle -= 5;
    neck_servo.write(neck_angle);
    delay(5);
  }
}

//別ウィンドウアクション
// ホーム立ち位置
void standhome(){
  joint2.write(home_joint2);
  joint3.write(home_joint3);
  joint4.write(home_joint4);
  joint5.write(home_joint5);
  joint6.write(home_joint6);
  joint7.write(home_joint7);
  joint8.write(home_joint8);
  joint9.write(home_joint9);
}

// 腕を伸ばし地面に接地
void sithome(){
    joint2.write(135);
    joint3.write(65);
    joint4.write(45);
    joint5.write(110);
    joint6.write(135);
    joint7.write(80);
    joint8.write(45);
    joint9.write(110);
}

// 素早くアップダウン()
void downaction(){
  sithome();
  delay(100);
  standhome();
  delay(100);
}

// 手を振る
void wink(){
  standhome();
  joint9.write(home_joint9-30);
  
  joint5.write(30);
  joint4.write(home_joint4 + 60);
  delay(300);
  joint4.write(home_joint4 - 60);
  delay(300);
}

// 起き上がる動作1
void stand1(){
  sithome();
  joint2.write(170);
  delay(300);
  joint2.write(home_joint2);
  delay(300);
  joint4.write(10);
  delay(300);
  joint4.write(home_joint4);
  delay(300);
  joint6.write(170);
  delay(300);
  joint6.write(home_joint6);
  delay(300);
  joint8.write(10);
  delay(300);
  joint8.write(home_joint8);
  delay(300);
  
  joint3.write(home_joint3);
  joint5.write(home_joint5);
  joint7.write(home_joint7);
  joint9.write(home_joint9);
}

// 起き上がる動作2
void stand2(){
  sithome();
  joint2.write(175);
  joint4.write(5);
  joint6.write(175);
  joint8.write(5);
  delay(600);
    
  joint2.write(home_joint2);
  joint4.write(home_joint4);
  joint6.write(home_joint6);
  joint8.write(home_joint8);
  delay(600);
  
  joint3.write(home_joint3);
  joint5.write(home_joint5);
  joint7.write(home_joint7);
  joint9.write(home_joint9);
}

// 起き上がる動作3
void stand3(){ 
  sithome();
  int i;
  int j = 90;
  int k = 90;
  joint2.write(home_joint2);
  joint4.write(home_joint4);
  joint6.write(home_joint6);
  joint8.write(home_joint8);
  for(i = 90; i < 165; i++)
  {
    joint5.write(i);
    j = j - 1;
    joint3.write(j);
    delay(20);
  }
  
  for(i = 115; i < 165; i++)
  {
    joint9.write(i);
    k = k - 1;
    joint7.write(k);
    delay(20);
  }
}

// 体をクネクネ動かす
void twist(){
  joint3.write(home_joint3);
  joint5.write(home_joint5);
  joint7.write(home_joint7);
  joint9.write(home_joint9);
  
  for(int right=90;right<170;right++){
      joint2.write(right);
      joint6.write(right);
      joint4.write(right-90);
      joint8.write(right-90);
      delay(10);
  }

   for(int right=170;right>90;right--){
      joint2.write(right);
      joint6.write(right);
      joint4.write(right-90);
      joint8.write(right-90);
      delay(10);
  }

}