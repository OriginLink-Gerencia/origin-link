import { messageFrom } from "./http";

describe("messageFrom", () => {
  it("traduce los errores de validación al español", () => {
    const detail = [{ loc: ["body", "password"], msg: "String should have at least 8 characters" }];
    expect(messageFrom(detail, 422)).toBe("Revisa la contraseña: debe tener al menos 8 caracteres");
  });
  it("traduce campo obligatorio y correo no válido", () => {
    expect(messageFrom([{ loc: ["body", "cantidad_kg"], msg: "Field required" }], 422)).toBe("Revisa la cantidad: es obligatorio");
    expect(messageFrom([{ loc: ["body", "email"], msg: "value is not a valid email address: x" }], 422)).toBe("Revisa el correo: no es un correo válido");
  });
  it("deja pasar los textos ya escritos en español", () => {
    expect(messageFrom("La cantidad supera las existencias del lote", 400)).toBe("La cantidad supera las existencias del lote");
  });
});
