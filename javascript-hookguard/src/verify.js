import { createHmac, timingSafeEqual } from "node:crypto";

export function signPayload(rawBody, secret) {
  return createHmac("sha256", secret).update(rawBody).digest("hex");
}

export function verifySignature(rawBody, suppliedHex, secret) {
  if (typeof suppliedHex !== "string" || !/^[a-f0-9]{64}$/i.test(suppliedHex)) {
    return false;
  }
  const expected = Buffer.from(signPayload(rawBody, secret), "hex");
  const supplied = Buffer.from(suppliedHex, "hex");
  return supplied.length === expected.length && timingSafeEqual(supplied, expected);
}
