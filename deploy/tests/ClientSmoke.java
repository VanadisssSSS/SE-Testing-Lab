import com.fasterxml.jackson.databind.DeserializationFeature;
import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.sconnect.server.service.simulation.SimulationClient;
import com.sconnect.server.service.simulation.SimulationClient.Response;
import java.io.IOException;
import java.net.URI;
import java.time.Duration;
import java.util.HashSet;
import java.util.Map;

/** G0 v1 smoke test for the internal HTTP client and the live solver. */
public final class ClientSmoke {
    private static final ObjectMapper JSON = new ObjectMapper()
            .enable(DeserializationFeature.FAIL_ON_READING_DUP_TREE_KEY)
            .enable(DeserializationFeature.FAIL_ON_TRAILING_TOKENS);

    private static void require(boolean ok, String label) {
        if (!ok) {
            throw new AssertionError(label);
        }
    }

    private static void measurements(JsonNode rows, String field,
                                     Map<String, Double> reference, double tolerance) {
        require(rows.isArray() && rows.size() == reference.size(), "Wrong row count for " + field);
        var seen = new HashSet<String>();
        for (JsonNode row : rows) {
            String id = row.path("id").textValue();
            require(row.isObject() && row.size() == 2 && id != null && reference.containsKey(id)
                    && seen.add(id), "Invalid or duplicate ID for " + field);
            JsonNode value = row.path(field);
            require(value.isNumber() && Double.isFinite(value.doubleValue())
                    && Math.abs(value.doubleValue() - reference.get(id)) <= tolerance,
                    "Invalid " + field + " for " + id);
        }
    }

    private static void checkSuccess(Response response) throws IOException {
        require(response.statusCode() == 200, "Expected HTTP 200");
        JsonNode result = JSON.readTree(response.body());
        require(result.isObject() && result.size() == 4
                && "two-bus-20kv-v1".equals(result.path("caseId").textValue())
                && result.path("converged").isBoolean() && result.path("converged").booleanValue(),
                "Wrong result fields, case or convergence");
        measurements(result.path("buses"), "voltagePu",
                Map.of("BUS-SLACK", 1.0, "BUS-LOAD", 0.9991989968543008), 1e-8);
        measurements(result.path("lines"), "loadingPercent", Map.of("LINE-1", 30.162729307766934), 1e-5);
        System.out.println("HTTP 200 " + result);
    }

    private static boolean isUnknownCase(Response response) throws IOException {
        return response.statusCode() == 404 && "UNKNOWN_CASE".equals(
                JSON.readTree(response.body()).path("error").path("code").textValue());
    }

    public static void main(String[] args) throws Exception {
        String internal = "{\"error\":{\"code\":\"INTERNAL_ERROR\"}}";
        String unknown = "{\"error\":{\"code\":\"UNKNOWN_CASE\"}}";
        require(!isUnknownCase(new Response(500, internal)), "500 mistaken for unknown case");
        require(!isUnknownCase(new Response(500, unknown)), "Ignored HTTP status");
        require(!isUnknownCase(new Response(404, internal)), "Ignored error code");
        System.out.println("PASS synthetic 500 INTERNAL_ERROR, 500 UNKNOWN_CASE, 404 INTERNAL_ERROR rejected");

        SimulationClient client = new SimulationClient(URI.create("http://simulation:8080/simulate"),
                Duration.ofSeconds(2), Duration.ofSeconds(5));
        checkSuccess(client.run("{\"caseId\":\"two-bus-20kv-v1\"}"));
        require(isUnknownCase(client.run("{\"caseId\":\"missing\"}")), "Expected HTTP 404 UNKNOWN_CASE");
        System.out.println("PASS real HTTP 200 fields and numeric references, HTTP 404 UNKNOWN_CASE");
    }
}
