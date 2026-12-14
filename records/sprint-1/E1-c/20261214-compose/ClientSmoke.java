import com.sconnect.server.service.simulation.SimulationClient;
import java.io.IOException;
import java.net.URI;
import java.time.Duration;

/** Transport check for the standalone client from PR #10. */
public final class ClientSmoke {
    public static void main(String[] args) throws Exception {
        SimulationClient client = new SimulationClient(
                URI.create("http://simulation:8080/simulate"),
                Duration.ofSeconds(2), Duration.ofSeconds(5));
        String result = client.run("{\"caseId\":\"two-bus-20kv-v1\"}");
        System.out.println(result);
        try {
            client.run("{\"caseId\":\"missing\"}");
            throw new AssertionError("Expected the client to reject an unknown case");
        } catch (IOException failure) {
            if (!"Simulation service returned an unsuccessful response".equals(failure.getMessage())) {
                throw failure;
            }
            System.out.println("PASS unknown case rejected by the HTTP client");
        }
    }
}
