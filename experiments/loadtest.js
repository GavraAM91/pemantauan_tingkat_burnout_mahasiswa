import http from "k6/http";
import { check } from "k6";

const csv = open("./sample/sample_200.csv", "b");

export const options = {
  vus: 20,
  duration: "2m",
  thresholds: {
    http_req_duration: ["p(95)<1000", "p(99)<2000"],
    http_req_failed: ["rate<0.01"],
  },
};

export default function () {
  const res = http.post("http://localhost:8000/analisis", {
    file: http.file(csv, "sample_200.csv", "text/csv"),
  });
  check(res, { "status 200": (r) => r.status === 200 });
}
