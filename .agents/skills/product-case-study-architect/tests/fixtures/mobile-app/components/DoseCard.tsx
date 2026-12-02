import React from "react";
import { View, Text, Pressable, StyleSheet } from "react-native";

export function DoseCard({ dose, onToggle }: { dose: { id: string; name: string; status: string }; onToggle: () => void }) {
  return (
    <View style={styles.card}>
      <Text>{dose.name}</Text>
      <Pressable onPress={onToggle} accessibilityLabel={`Mark ${dose.name} taken`} style={styles.badge}>
        <Text style={dose.status === "overdue" ? styles.overdue : styles.pending}>{dose.status}</Text>
      </Pressable>
    </View>
  );
}

const styles = StyleSheet.create({
  card: { padding: 16, backgroundColor: "#ffffff", borderRadius: 12 },
  badge: { width: 32, height: 32, justifyContent: "center", alignItems: "center" },
  overdue: { color: "#dc2626" },
  pending: { color: "#0d9488" }
});
