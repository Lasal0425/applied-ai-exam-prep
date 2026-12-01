import type { Metadata } from "next";
import MockExam from "@/components/MockExam";
import { figuresFor, mock, topicNames } from "@/lib/bank";

export const metadata: Metadata = { title: "Mock paper" };

export default function MockPage() {
  return <MockExam sec={mock} figures={figuresFor(mock)} topics={topicNames} />;
}
