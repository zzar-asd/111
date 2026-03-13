/**
 * 一个简单的 Java 程序示例
 * 演示基本的 Java 功能：输入输出、循环、条件判断等
 */
public class HelloWorld {
    
    public static void main(String[] args) {
        // 打印欢迎信息
        System.out.println("=== Java 程序示例 ===");
        System.out.println("Hello, World!");
        System.out.println();
        
        // 演示变量和基本运算
        int a = 10;
        int b = 5;
        System.out.println("基本运算演示:");
        System.out.println(a + " + " + b + " = " + (a + b));
        System.out.println(a + " - " + b + " = " + (a - b));
        System.out.println(a + " * " + b + " = " + (a * b));
        System.out.println(a + " / " + b + " = " + (a / b));
        System.out.println();
        
        // 演示循环
        System.out.println("循环演示 (1 到 5):");
        for (int i = 1; i <= 5; i++) {
            System.out.println("数字: " + i);
        }
        System.out.println();
        
        // 演示条件判断
        System.out.println("条件判断演示:");
        int score = 85;
        if (score >= 90) {
            System.out.println("成绩优秀！");
        } else if (score >= 80) {
            System.out.println("成绩良好！");
        } else if (score >= 70) {
            System.out.println("成绩中等！");
        } else {
            System.out.println("需要加油！");
        }
        System.out.println();
        
        // 演示数组
        System.out.println("数组演示:");
        String[] fruits = {"苹果", "香蕉", "橙子", "葡萄"};
        System.out.println("我喜欢的水果:");
        for (String fruit : fruits) {
            System.out.println("- " + fruit);
        }
        System.out.println();
        
        System.out.println("=== 程序结束 ===");
    }
}
