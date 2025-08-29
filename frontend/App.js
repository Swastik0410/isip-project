import React, {useState} from 'react';
import { Text, View, TextInput, Button, Alert } from 'react-native';

export default function App() {
  const [name, setName] = useState('');

  async function verifyAdvisor(){
    try{
      const resp = await fetch('http://10.0.2.2:8000/verify/advisor', {
        method: 'POST',
        headers: {'Content-Type':'application/json'},
        body: JSON.stringify({name})
      });
      const j = await resp.json();
      Alert.alert('Verification', JSON.stringify(j));
    }catch(e){
      Alert.alert('Error', String(e));
    }
  }

  return (
    <View style={{padding: 20, marginTop: 40}}>
      <Text style={{fontSize:20}}>SafeInvest — Verify Advisor</Text>
      <TextInput placeholder="Advisor name" value={name} onChangeText={setName} style={{borderWidth:1, marginTop:20, padding:10}} />
      <Button title="Verify" onPress={verifyAdvisor} />
    </View>
  );
}
