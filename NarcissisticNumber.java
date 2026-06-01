/**
 * 水仙花数工具类
 * 水仙花数是指一个 n 位数，其各位数字的 n 次幂之和等于该数本身
 * 例如：153 = 1^3 + 5^3 + 3^3
 */
public class NarcissisticNumber {

    /**
     * 判断一个数是否为水仙花数
     * @param number 待判断的数字
     * @return 如果是水仙花数返回 true，否则返回 false
     */
    public static boolean isNarcissistic(int number) {
        if (number < 0) {
            return false;
        }

        // 将数字转换为字符串以获取位数
        String numStr = String.valueOf(number);
        int n = numStr.length();

        int sum = 0;
        int temp = number;

        // 计算各位数字的 n 次幂之和
        while (temp > 0) {
            int digit = temp % 10;
            sum += Math.pow(digit, n);
            temp /= 10;
        }

        return sum == number;
    }

    /**
     * 查找指定范围内的所有水仙花数
     * @param start 起始值（包含）
     * @param end 结束值（包含）
     * @return 水仙花数数组
     */
    public static int[] findNarcissisticNumbers(int start, int end) {
        // 先统计有多少个水仙花数
        int count = 0;
        for (int i = start; i <= end; i++) {
            if (isNarcissistic(i)) {
                count++;
            }
        }

        // 创建数组并填充
        int[] result = new int[count];
        int index = 0;
        for (int i = start; i <= end; i++) {
            if (isNarcissistic(i)) {
                result[index++] = i;
            }
        }

        return result;
    }

    /**
     * 主方法 - 测试示例
     */
    public static void main(String[] args) {
        // 测试单个数字
        int testNumber = 153;
        System.out.println(testNumber + " 是水仙花数吗？" + isNarcissistic(testNumber));

        testNumber = 370;
        System.out.println(testNumber + " 是水仙花数吗？" + isNarcissistic(testNumber));

        testNumber = 371;
        System.out.println(testNumber + " 是水仙花数吗？" + isNarcissistic(testNumber));

        testNumber = 407;
        System.out.println(testNumber + " 是水仙花数吗？" + isNarcissistic(testNumber));

        testNumber = 100;
        System.out.println(testNumber + " 是水仙花数吗？" + isNarcissistic(testNumber));

        // 查找 1-10000 范围内的所有水仙花数
        System.out.println("\n1-10000 范围内的水仙花数：");
        int[] narcissisticNumbers = findNarcissisticNumbers(1, 10000);
        for (int num : narcissisticNumbers) {
            System.out.print(num + " ");
        }
        System.out.println();
        System.out.println("共找到 " + narcissisticNumbers.length + " 个水仙花数");
    }
}
