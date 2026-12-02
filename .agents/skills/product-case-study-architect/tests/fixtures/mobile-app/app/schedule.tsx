import React, { useState } from "react";
import { View, Text, TextInput } from "react-native";

export default function ScheduleScreen() {
  const [frequency, setFrequency] = useState("Daily");
  // TODO: persist changes to local SQLite and prompt on unsaved back navigation
  return (
    <View>
      <Text>Medication Schedule ({frequency})</Text>
      <TextInput value={frequency} onChangeText={setFrequency} accessibilityLabel="Schedule frequency" />
    </View>
  );
}
