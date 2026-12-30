import test from "node:test";
import assert from "node:assert/strict";
import { signPayload, verifySignature } from "../src/verify.js";

test("accepts a correct HMAC signature", () => {
  const body = Buffer.from('{"event":"created"}');
  const signature = signPayload(body, "test-secret");
  assert.equal(verifySignature(body, signature, "test-secret"), true);
});

test("rejects wrong secret, malformed signature, and changed body", () => {
  const body = Buffer.from('{"event":"created"}');
  const signature = signPayload(body, "test-secret");
  assert.equal(verifySignature(body, signature, "wrong-secret"), false);
  assert.equal(verifySignature(body, "not-a-signature", "test-secret"), false);
  assert.equal(verifySignature(Buffer.from("{}"), signature, "test-secret"), false);
});
