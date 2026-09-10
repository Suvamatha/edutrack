import 'package:flutter/material.dart';

void main() {
  runApp(const EduTrackApp());
}

class EduTrackApp extends StatelessWidget {
  const EduTrackApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: EduTrack,
      theme: ThemeData(
        colorScheme: ColorScheme.fromSeed(seedColor: Colors.indigo),
        useMaterial3: true
      ),
      home: const LoginScreen(),
      
    );
  }
}

class LoginScreen extends StatefulWidget {
  const LoginScreen({super.key});

  @override
  State<LoginScreen> createState() => _LoginScreenState();
}

class _LoginScreenState extends State<LoginScreen> {
  final emailController = TextEditingController();
  final passwordController = TextEditingController();

  final _fakeUsers = {
    'admin@test.com': 'admin123',
    'student@test.com': 'student123',
  };

  void _handLogin() {
    final email = emailController.text.trim();
    final password = passwordController.text.trim();
  }

  @override
  Widget build(BuildContext context) {
    return const Placeholder();
  }
}
//fuesauf