import static org.junit.jupiter.api.Assertions.assertEquals;
import org.junit.jupiter.api.Test;

class AppTest {
    @Test
    void messageIsCorrect() {
        assertEquals("Welcome to Jenkins Maven Build Automation", App.message());
    }
}
