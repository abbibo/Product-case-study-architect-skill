import React, { useState } from "react";
import { View, Text, Pressable } from "react-native";
import { DoseCard } from "../../components/DoseCard";

export default function TodayScreen() {
  const [doses, setDoses] = useState([
    { id: "d1", name: "Lisinopril 10mg", window: "Morning", status: "pending" as const },
    { id: "d2", name: "Metformin 500mg", window: "Evening", status: "overdue" as const }
  ]);
  const [isLoading] = useState(false);

  if (isLoading) {
    return <View aria-busy={true}><Text>Loading schedule...</Text></View>;
  }
  if (doses.length === 0) {
    return <View><Text>No doses scheduled today.</Text></View>;
  }
  return (
    <View>
      {doses.map((d) => (
        <DoseCard key={d.id} dose={d} onToggle={() => setDoses(doses)} />
      ))}
    </View>
  );
}
