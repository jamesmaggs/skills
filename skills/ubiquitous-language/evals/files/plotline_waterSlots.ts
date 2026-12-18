export interface WaterSlot {
  plotId: string;
  date: string; // YYYY-MM-DD
  startsAt: string; // HH:MM
}

const slots: WaterSlot[] = [];

export function bookWaterSlot(plotId: string, date: string, startsAt: string): WaterSlot {
  if (slots.some((s) => s.plotId === plotId && s.date === date)) {
    throw new Error("A plot may book one water slot per day");
  }
  const slot = { plotId, date, startsAt };
  slots.push(slot);
  return slot;
}

export function waterSlotsOn(date: string): WaterSlot[] {
  return slots.filter((s) => s.date === date);
}
