import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.atomic.AtomicInteger;

public class PhantomOrderBook {
    private ConcurrentHashMap<String, AtomicInteger> orderBook = new ConcurrentHashMap<>();

    public void placeOrder(String stock, int quantity) {
        orderBook.merge(stock, new AtomicInteger(quantity), (existing, newVal) -> {
            existing.addAndGet(newVal.get());
            return existing;
        });
        System.out.println("Order placed: " + stock + " x" + quantity);
    }

    public int getQuantity(String stock) {
        AtomicInteger qty = orderBook.get(stock);
        return qty != null ? qty.get() : 0;
    }

    public static void main(String[] args) throws InterruptedException {
        PhantomOrderBook book = new PhantomOrderBook();

        Thread t1 = new Thread(() -> {
            for (int i = 0; i < 100; i++) book.placeOrder("AAPL", 10);
        });
        Thread t2 = new Thread(() -> {
            for (int i = 0; i < 100; i++) book.placeOrder("AAPL", 10);
        });

        t1.start();
        t2.start();
        t1.join();
        t2.join();

        System.out.println("Final AAPL quantity: " + book.getQuantity("AAPL"));
        System.out.println("Expected: 2000");
    }
}
